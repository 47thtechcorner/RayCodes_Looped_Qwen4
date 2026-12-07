from scheduler import JobScheduler
from metrics import MetricsCollector


def bootstrap() -> None:
    metrics = MetricsCollector()
    scheduler = JobScheduler(metrics=metrics)
    scheduler.dispatch("nightly_index")

