import logging
from prometheus_client import Counter

# Define counters
log_errors_total = Counter("django_log_errors_total", "Total number of error logs")
log_warnings_total = Counter("django_log_warnings_total", "Total number of warning logs")

class PrometheusLogHandler(logging.Handler):
    def emit(self, record):
        if record.levelno >= logging.ERROR:
            log_errors_total.inc()
        elif record.levelno == logging.WARNING:
            log_warnings_total.inc()
