while true; do
  curl -s -o /dev/null -X POST localhost:8000/orders
  curl -s -o /dev/null localhost:8000/health
  curl -s -o /dev/null localhost:8000/boom
  sleep 0.5
done
