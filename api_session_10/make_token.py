import os, sys, time, jwt

# python make_token.py      -> token còn hạn 1 giờ
# python make_token.py -60  -> token đã hết hạn
ttl = int(sys.argv[1]) if len(sys.argv) > 1 else 3600
payload = {"sub": "user1", "exp": int(time.time()) + ttl}
print(jwt.encode(payload, os.environ["JWT_SECRET"], algorithm="HS256"))
