#!/bin/bash
IMG=ghcr.io/hsrassiw/hk1_2627_int3505e_1:$1

OLD=$(docker inspect -f '{{.Config.Image}}' api)

docker pull $IMG || exit 1
docker rm -f api
docker run -d --name api --restart unless-stopped -p 8000:8000 $IMG
sleep 5

if curl -f http://localhost:8000/healthz; then
  echo "deploy ok: $1"
else
  echo "healthz loi, rollback ve $OLD"
  docker rm -f api
  docker run -d --name api --restart unless-stopped -p 8000:8000 $OLD
  exit 1
fi
