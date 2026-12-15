import time
from datetime import datetime, timedelta
from flask import request, g
from sqlalchemy import Column, Integer, String, Float, DateTime, func
from sqlalchemy.orm import declarative_base, Session

Base = declarative_base()


class ApiEvent(Base):
    __tablename__ = "api_events"
    id = Column(Integer, primary_key=True)
    customer_id = Column(String(64), index=True)
    endpoint = Column(String(128), index=True)
    status = Column(Integer, index=True)
    latency_ms = Column(Float)
    created_at = Column(DateTime, index=True)


def install_analytics(app, engine):
    Base.metadata.create_all(engine)

    @app.before_request
    def start_timer():
        g.start_time = time.perf_counter()

    @app.after_request
    def log_event(response):
        if request.path.startswith("/api/v1/admin"):
            return response

        endpoint = request.endpoint
        if endpoint is None:
            endpoint = "unknown"

        # request bị 401 thì chưa biết là khách nào
        customer_id = g.get("customer_id", "anon")

        event = ApiEvent(
            customer_id=customer_id,
            endpoint=endpoint,
            status=response.status_code,
            latency_ms=(time.perf_counter() - g.start_time) * 1000,
            created_at=datetime.now(),
        )
        with Session(engine) as db:
            db.add(event)
            db.commit()
        return response


def get_metrics(engine):
    start_of_today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    thirty_days_ago = datetime.now() - timedelta(days=30)

    with Session(engine) as db:
        today_calls = (
            db.query(func.count(ApiEvent.id))
            .filter(ApiEvent.created_at >= start_of_today)
            .scalar()
        )
        today_errors = (
            db.query(func.count(ApiEvent.id))
            .filter(ApiEvent.created_at >= start_of_today)
            .filter(ApiEvent.status >= 400)
            .scalar()
        )
        avg_latency_ms = (
            db.query(func.avg(ApiEvent.latency_ms))
            .filter(ApiEvent.created_at >= start_of_today)
            .scalar()
        )
        api_mau_30d = (
            db.query(func.count(func.distinct(ApiEvent.customer_id)))
            .filter(ApiEvent.created_at >= thirty_days_ago)
            .filter(ApiEvent.customer_id != "anon")
            .scalar()
        )

    if avg_latency_ms is None:
        avg_latency_ms = 0

    return {
        "today_calls": today_calls,
        "today_errors": today_errors,
        "avg_latency_ms": round(avg_latency_ms, 2),
        "api_mau_30d": api_mau_30d,
    }
