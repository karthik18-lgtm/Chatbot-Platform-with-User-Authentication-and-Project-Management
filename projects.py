from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import Project
from schemas import ProjectCreate, ProjectOut
from crud import create_project

router = APIRouter()

@router.post("/", response_model=ProjectOut)
def create_new_project(project: ProjectCreate, db: Session = Depends(get_db), user_id: int = 1):
    # In a real app, user_id should come from authenticated user info (JWT token)
    return create_project(db, user_id, project)

@router.get("/", response_model=list[ProjectOut])
def read_projects(db: Session = Depends(get_db)):
    return db.query(Project).all()
