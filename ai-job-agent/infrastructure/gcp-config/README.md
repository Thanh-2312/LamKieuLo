# GCP Setup (Phase 1)

## 1) Chuẩn bị
- Tạo/Giữ `GCP_PROJECT_ID`
- Chọn region ví dụ: `us-central1`
- Cài `gcloud` và đăng nhập bằng tài khoản có quyền admin cho project

## 2) Enable APIs bắt buộc
Bật các API sau (danh sách tham chiếu theo kiến trúc):
- `aiplatform.googleapis.com` (Vertex AI)
- `run.googleapis.com` (Cloud Run)
- `alloydb.googleapis.com` (AlloyDB)
- `pubsub.googleapis.com` (Pub/Sub)
- `cloudscheduler.googleapis.com` (Cloud Scheduler)
- `eventarc.googleapis.com` (Eventarc)
- `documentai.googleapis.com` (Document AI)
- `storage-component.googleapis.com` / `storage-api.googleapis.com` (Cloud Storage)
- `cloudresourcemanager.googleapis.com` (quản lý tài nguyên)
- (sau này) Gmail/Calendar APIs cho integration

Bạn có thể bật theo script gợi ý:
- `gcloud services enable <api1> <api2> ...`

## 3) AlloyDB + pgvector
- Tạo AlloyDB cluster/instance cho PostgreSQL
- Đảm bảo extension `vector` (pgvector) sẵn sàng
- Phase 1 đã có Alembic migration để tạo schema và index

## 4) Firebase
- Tạo Firebase project
- Bật Firebase Authentication (Email/Google tùy chọn)
- Bật Firebase Cloud Messaging (FCM)

## 5) Deploy backend
- Build Docker cho FastAPI (Cloud Run)
- Thiết lập các env vars từ `ai-job-agent/.env.example`

