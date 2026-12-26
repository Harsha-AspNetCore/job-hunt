import json
from datetime import date
from pathlib import Path

from langchain.tools import tool

JOBS_FILE = Path("jobs.json")
RESUME_FILE = Path("resume.txt")
SHORTLIST_FILE = Path("shortlist.json")


@tool
def today() -> str:
    """Returns today's date, in YYYY-MM-DD form."""
    return date.today().isoformat()


@tool
def days_until(deadline: str, start: str) -> str:
    """Counts the days from the start date to the deadline. Both dates are in YYYY-MM-DD form. Use the today tool first, to get today's date as the start."""
    days = (date.fromisoformat(deadline) - date.fromisoformat(start)).days
    return f"{days} days from {start} to {deadline}"


def load_jobs() -> list[dict]:
    """Returns every job listing from the jobs file."""
    return json.loads(JOBS_FILE.read_text(encoding="utf-8"))


def jobs_by_id() -> dict[int, dict]:
    """Returns the job listings in a dictionary, keyed by their IDs."""
    return {job["id"]: job for job in load_jobs()}


def summary(job: dict) -> str:
    """Returns one line about a job: its ID, title, company, place and salary."""
    place = f"{job['city']}, {job['state']}"
    if job["remote"]:
        place = f"remote, from {place}"
    return f"Job {job['id']}: {job['title']} at {job['company']}, {place}, ${job['salary']:,} a year"


def no_job(job_id: int) -> str:
    """Returns the message for a job ID that isn't in the jobs file."""
    return f"There is no job {job_id}. Use search_jobs to find the job IDs."


def job_words(job: dict) -> str:
    """Returns a job's title and skills as one lower-case text, for keyword searches."""
    return f"{job['title']} {' '.join(job['skills'])}".lower()


@tool
def search_jobs(keyword: str, city: str | None = None, remote: bool = False) -> str:
    """Finds jobs whose title or skills contain the keyword, such as Python or Data Analyst. Optionally keeps only one city, or only remote jobs."""
    found = [job for job in load_jobs() if keyword.lower() in job_words(job)]
    if city:
        found = [job for job in found if job["city"].lower() == city.lower()]
    if remote:
        found = [job for job in found if job["remote"]]
    if not found:
        return "No jobs match. Try a shorter keyword, or leave out the city."
    return "\n".join(summary(job) for job in found)


@tool
def get_job_details(job_id: int) -> str:
    """Returns the full listing of one job, with its skills, deadline and description."""
    job = jobs_by_id().get(job_id)
    if job is None:
        return no_job(job_id)
    return json.dumps(job, indent=2)


def resume_skills() -> set[str]:
    """Returns the skills on the Skills line of the resume."""
    for line in RESUME_FILE.read_text(encoding="utf-8").splitlines():
        if line.startswith("Skills:"):
            return {skill.strip() for skill in line.removeprefix("Skills:").split(",")}
    return set()


@tool
def match_resume(job_id: int) -> str:
    """Compares the resume's skills with one job's skills. Returns the matching skills, the missing skills and a match score."""
    job = jobs_by_id().get(job_id)
    if job is None:
        return no_job(job_id)
    wanted = set(job["skills"])
    have = resume_skills()
    matching = sorted(wanted & have)
    missing = sorted(wanted - have)
    score = round(len(matching) / len(wanted) * 100)
    return f"Job {job_id} matches {score}%. Matching: {', '.join(matching)}. Missing: {', '.join(missing) or 'nothing'}."


@tool
def shortlist_job(job_id: int) -> str:
    """Saves one job to the user's shortlist file. Use it only when the user asks to save or shortlist a job."""
    job = jobs_by_id().get(job_id)
    if job is None:
        return no_job(job_id)
    shortlist = []
    if SHORTLIST_FILE.exists():
        shortlist = json.loads(SHORTLIST_FILE.read_text(encoding="utf-8"))
    if job_id in shortlist:
        return f"Job {job_id} is already on the shortlist."
    shortlist.append(job_id)
    SHORTLIST_FILE.write_text(json.dumps(shortlist), encoding="utf-8")
    return f"Saved to the shortlist: {summary(job)}"
