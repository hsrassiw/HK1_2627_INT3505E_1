from sqlalchemy import create_engine
from app import app
from analytics import install_analytics

engine = create_engine("sqlite:///analytics.db")
install_analytics(app, engine)

if __name__ == "__main__":
    app.run(port=5000)
