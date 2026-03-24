# Terraform (Skeleton) - Phase 1

Mục tiêu file Terraform này là tạo sẵn phần “Enable APIs + Pub/Sub topics cơ bản”.
Phần Cloud Run/AlloyDB/Vertex/GCS/Firebase nên bổ sung ở Phase 2/3 khi bạn đã chốt resource naming và IAM.

## Chạy
1. `cd infrastructure/terraform`
2. `terraform init`
3. `terraform apply`

## Gợi ý
- Điền `gcp_project_id` và `gcp_region` trong `terraform.tfvars`.
- Tránh hardcode secrets; dùng Secret Manager/IAM ở giai đoạn sau.

