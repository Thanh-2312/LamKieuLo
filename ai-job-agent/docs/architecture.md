# Kiến trúc (Overview)

## 5 tầng
1. `frontend` (Next.js + Tailwind, Firebase App Hosting)
2. `backend` (FastAPI chạy trên Cloud Run Gen2, LangGraph orchestration, Pub/Sub + Eventarc)
3. `AI brain` (Vertex AI: Gemini Pro/Flash, Embeddings, Document AI)
4. `memory` (AlloyDB pgvector cho vector search, Memorystore Redis cho cache/session, Cloud Storage cho file)
5. `external APIs` (Adzuna, Gmail, Google Calendar, Firebase FCM)

## Phase 1 hiện tại
- Backend FastAPI đã có contract endpoint cho 5 workflow + Alembic migration cho schema AlloyDB/pgvector.
- Frontend đã có 5 trang chính (Dashboard/Jobs/CV Optimizer/Interview/Settings) để demo UI.
- Logic AI và tích hợp external APIs sẽ được triển khai ở Phase 2/3.

