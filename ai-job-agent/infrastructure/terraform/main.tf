locals {
  apis = [
    "aiplatform.googleapis.com",
    "run.googleapis.com",
    "alloydb.googleapis.com",
    "pubsub.googleapis.com",
    "cloudscheduler.googleapis.com",
    "eventarc.googleapis.com",
    "documentai.googleapis.com",
    "storage-component.googleapis.com",
    "cloudresourcemanager.googleapis.com"
  ]
}

resource "google_project_service" "enable_apis" {
  for_each                   = toset(local.apis)
  project                    = var.gcp_project_id
  service                    = each.value
  disable_on_destroy        = false
  disable_dependent_services = false
}

resource "google_pubsub_topic" "job_hunt" {
  name    = "job-hunt-events"
  project = var.gcp_project_id
}

resource "google_pubsub_topic" "cv_optimize" {
  name    = "cv-optimize-events"
  project = var.gcp_project_id
}

resource "google_pubsub_topic" "email_draft" {
  name    = "email-draft-events"
  project = var.gcp_project_id
}

resource "google_pubsub_topic" "calendar_invite" {
  name    = "calendar-invite-events"
  project = var.gcp_project_id
}

