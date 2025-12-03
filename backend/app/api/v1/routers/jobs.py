from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.schemas.job import JobCreate, JobRead
from app.crud.jobs import create_job, get_jobs, get_job

router = APIRouter()

@router.post("/jobs/", response_model=JobRead)
def create_job_endpoint(job: JobCreate, db: Session = Depends(get_db)):
    db_job = create_job(db=db, job=job)
    if db_job is None:
        raise HTTPException(status_code=400, detail="Job could not be created")
    return db_job

@router.get("/jobs/", response_model=list[JobRead])
def read_jobs(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    jobs = get_jobs(db=db, skip=skip, limit=limit)
    return jobs

@router.get("/jobs/{job_id}", response_model=JobRead)
def read_job(job_id: int, db: Session = Depends(get_db)):
    job = get_job(db=db, job_id=job_id)
    if job is None:
        raise HTTPException(status_code=404, detail="Job not found")
    return job