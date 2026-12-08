from fastapi import FastAPI
from jobfeed.feed import load, search

app = FastAPI(title="Job Feed API")
JOBS = load("data/jobs.json")


@app.get("/jobs")
def get_jobs(city: str | None = None, q: str | None = None, fresher_only: bool = True):
    return search(JOBS, city=city, role_contains=q, fresher_only=fresher_only)