from __future__ import annotations

from tenacity import retry, stop_after_attempt, wait_exponential_jitter


def default_retry():
    return retry(
        reraise=True,
        stop=stop_after_attempt(4),
        wait=wait_exponential_jitter(initial=1, max=10),
    )

