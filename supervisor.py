import os
import redis
import time
from dotenv import load_dotenv

load_dotenv()

REDIS_URL = os.getenv("REDIS_URL")
r = redis.Redis.from_url(REDIS_URL, decode_responses=True)


while True:
    workers = r.zrangebyscore("heartbeat",0, time.time() - 30)
    for worker in workers:
        r.zrem("heartbeat", worker)
        print("Worker", worker, "is dead")
        while(r.exists(f"processing:{worker}")):
            r.lmove(f"processing:{worker}","jobs","RIGHT","LEFT")
    time.sleep(10)