import os
import redis
import json
import time
import uuid
import threading
from dotenv import load_dotenv

load_dotenv()

REDIS_URL = os.getenv("REDIS_URL")
r = redis.Redis.from_url(REDIS_URL, decode_responses=True)


worker_id = str(uuid.uuid4())



def send_heartbeat(worker_id):
    while True:
        r.zadd("heartbeat", {worker_id: time.time()})
        time.sleep(20)



threading.Thread(target=send_heartbeat,args=(worker_id,),daemon=True).start()
while True:
    payload = r.blmove("jobs", f"processing:{worker_id}", timeout=0, src="RIGHT", dest="LEFT")
    job_json = json.loads(payload)

    r.set(job_json["job_id"], json.dumps({"status": "processing"}))

    print("Starting Job for job id", job_json["job_id"], "with task type", job_json["task_type"], "and video url", job_json["video_url"])

    time.sleep(15)

    r.set(job_json["job_id"], json.dumps({"status": "completed"}))

    print("Job completed for job id", job_json["job_id"])
    
    r.lrem(f"processing:{worker_id}", 1, payload)