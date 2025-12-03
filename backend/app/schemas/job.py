from pydantic import BaseModel
from typing import Optional, List

class JobBase(BaseModel):
    title: str
    company: str
    location: str
    description: str
    skills: List[str]

class JobCreate(JobBase):
    pass

class JobUpdate(JobBase):
    pass

class Job(JobBase):
    id: int

    class Config:
        orm_mode = True