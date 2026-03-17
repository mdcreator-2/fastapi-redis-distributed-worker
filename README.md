# FastAPI Redis Distributed Worker System

A lightweight, robust distributed task queue system built with **FastAPI**, **Redis**, and a dedicated **Supervisor** for fault tolerance. This system is designed to handle asynchronous background jobs (like video processing) with automatic recovery of failed tasks.

## 🚀 Features

- **Distributed Architecture**: Decoupled API, Workers, and Supervisor.
- **Fault Tolerance**: Automatic job recovery if a worker dies (Supervisor pattern).
- **Heartbeat Monitoring**: Real-time status tracking of active workers.
- **Secure Configuration**: Uses environment variables for sensitive credentials.
- **Async API**: High-performance job submission via FastAPI.

## 🏗️ Architecture

```mermaid
graph TD
    Client[Client/UI] -->|POST /api/jobs| API[FastAPI app]
    API -->|LPUSH| RedisQueue[Redis: jobs list]
    API -->|SET| RedisState[Redis: job_id status]
    
    Worker[Worker Script] -->|BLMOVE| RedisQueue
    Worker -->|ZADD| RedisHeartbeat[Redis: heartbeat]
    Worker -->|SET| RedisState
    
    Supervisor[Supervisor Script] -->|ZRANGEBYSCORE| RedisHeartbeat
    Supervisor -->|LMOVE| RedisProcessing[Redis: processing:worker_id]
    RedisProcessing -->|Recover| RedisQueue
```

## 🛠️ Tech Stack

- **Python 3.x**
- **FastAPI**: API Framework
- **Redis**: Message Broker & State Store
- **python-dotenv**: Environment Management
- **Uvicorn**: ASGI Server

## ⚙️ Setup Instructions

### 1. Prerequisites
- Python installed
- Access to a Redis instance (e.g., Upstash, Redis Cloud, or local)

### 2. Environment Setup
Clone the repository and create a virtual environment:
```powershell
python -m venv .venv
.\.venv\Scripts\activate
pip install fastapi redis pydantic python-dotenv uvicorn
```

### 3. Configuration
Copy the `.env.example` to `.env` and add your Redis connection string:
```powershell
cp .env.example .env
```
Edit `.env`:
```env
REDIS_URL=rediss://default:your_password@your_endpoint:6379
```

## 🏃 Running the System

You need to run three separate processes:

1. **Start the API Server**:
   ```powershell
   .\.venv\Scripts\uvicorn main:app --reload
   ```

2. **Start a Worker**: (You can run multiple instances)
   ```powershell
   .\.venv\Scripts\python worker.py
   ```

3. **Start the Supervisor**:
   ```powershell
   .\.venv\Scripts\python supervisor.py
   ```

## 📡 API Endpoints

- **POST `/api/jobs`**: Submit a new task.
  - Body: `{"task_type": "string", "video_url": "string"}`
- **GET `/api/jobs/{job_id}`**: Check the status of a specific job.

## 🛡️ Security
- Secrets are managed via `.env` files.
- `.gitignore` is configured to prevent sensitive data from being committed.
