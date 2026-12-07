from worker_pool import WorkerPool
from metrics import MetricsCollector


class JobScheduler:
    def __init__(self, metrics: MetricsCollector) -> None:
        self.metrics = metrics
        self.pool = WorkerPool(scheduler=self)

    def dispatch(self, job_name: str) -> None:
        self.metrics.record("dispatch", job_name)
        self.pool.submit(job_name)

    def on_complete(self, job_name: str) -> None:
        self.metrics.record("complete", job_name)

