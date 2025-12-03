from sqlalchemy.orm import Session
from typing import List, Optional
from ..models.job import Job
from ..schemas.job import JobCreate, JobUpdate

def get_job(db: Session, job_id: int) -> Optional[Job]:
    return db.query(Job).filter(Job.id == job_id).first()

def get_jobs(db: Session, skip: int = 0, limit: int = 10) -> List[Job]:
    return db.query(Job).offset(skip).limit(limit).all()

def create_job(db: Session, job: JobCreate) -> Job:
    db_job = Job(**job.dict())
    db.add(db_job)
    db.commit()
    db.refresh(db_job)
    return db_job

def update_job(db: Session, job_id: int, job: JobUpdate) -> Optional[Job]:
    db_job = get_job(db, job_id)
    if db_job:
        for key, value in job.dict(exclude_unset=True).items():
            setattr(db_job, key, value)
        db.commit()
        db.refresh(db_job)
    return db_job

def delete_job(db: Session, job_id: int) -> Optional[Job]:
    db_job = get_job(db, job_id)
    if db_job:
        db.delete(db_job)
        db.commit()
    return db_job