import redis

r = redis.Redis(
    host="localhost",
    port=6379,
    db=0
)

r.set("username", "niraj")

print(r.get("username"))