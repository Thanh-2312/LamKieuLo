output "pubsub_topic_job_hunt" {
  value = google_pubsub_topic.job_hunt.name
}

output "pubsub_topic_cv_optimize" {
  value = google_pubsub_topic.cv_optimize.name
}

output "pubsub_topic_email_draft" {
  value = google_pubsub_topic.email_draft.name
}

output "pubsub_topic_calendar_invite" {
  value = google_pubsub_topic.calendar_invite.name
}

