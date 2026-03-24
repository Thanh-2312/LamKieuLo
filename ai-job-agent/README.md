# AI Job Agent (Hackathon 72h) - Google Cloud Stack

Repo skeleton cho dự án theo kiến trúc bạn yêu cầu. Phase 1 tập trung vào: backend FastAPI + endpoints contract + Alembic migrations + Docker cho Cloud Run + cấu trúc frontend Next.js.

## Cấu hình
1. Copy `.env.example` -> `.env` ở thư mục `ai-job-agent/`
2. Điền đủ biến môi trường (AlloyDB/Redis/GCS/GCP/Firebase...)

## Backend (local)
1. Tạo môi trường ảo (khuyến nghị)
   - `cd ai-job-agent/backend`
   - `python -m venv .venv`
   - `# Windows: .venv\Scripts\activate`
   - `pip install -r requirements.txt`
2. Chạy server
   - `uvicorn backend.main:app --reload --port 8000`
   - Mở: `http://localhost:8000/health`
3. Migration AlloyDB
   - `alembic -c backend/alembic.ini upgrade head`

## Cloud Run (build)
- Dùng Dockerfile: `infrastructure/docker/Dockerfile.backend`

## Frontend
- Khung Next.js + 5 pages sẽ được tạo tiếp theo Phase 1.
- Lưu ý: build/dev frontend cần `node`/`npm` cài trên máy.

## Ghi chú Phase 1
- 5 workflow endpoints đã có interface + validation Pydantic.
- Logic AI/integration (Adzuna/Gemini/GCS/Gmail/Calendar/FCM) sẽ được điền ở Phase 2/3.

