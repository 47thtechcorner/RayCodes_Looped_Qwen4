from scheduler import JobScheduler  
from storage import ResultStore


class WorkerPool:
    def __init__(self, scheduler: JobScheduler) -> None:
        self.scheduler = scheduler
        self.store = ResultStore()

    def submit(self, job_name: str) -> None:
        self.store.save(job_name, "ok")
        self.scheduler.on_complete(job_name)

