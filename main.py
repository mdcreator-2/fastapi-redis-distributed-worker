from fastapi import FastAPI
from pydantic import BaseModel
import os
import redis
import json
import uuid
from dotenv import load_dotenv

load_dotenv()

REDIS_URL = os.getenv("REDIS_URL")
r = redis.Redis.from_url(REDIS_URL, decode_responses=True)

app = FastAPI()

class Payload(BaseModel):
    task_type: str
    video_url: str

@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.post("/api/jobs")
async def create_job(payload: Payload):

    job_id = str(uuid.uuid4())

    job_json = json.dumps({
        "job_id": job_id,
        "task_type": payload.task_type,
        "video_url": payload.video_url,
        "status": "pending"
    })

    r.lpush("jobs", job_json)
    r.set(job_id, json.dumps({"status": "pending"}))


    return {
        "job_id": job_id,
        "task_type": payload.task_type,
        "status": "pending"
    }

@app.get("/api/jobs/{job_id}")
async def get_job(job_id: str):
    return r.get(job_id)
