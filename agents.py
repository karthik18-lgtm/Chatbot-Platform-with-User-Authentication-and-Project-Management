from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import Agent, Project
from schemas import AgentCreate, AgentOut
from crud import create_agent

router = APIRouter()

@router.post("/", response_model=AgentOut)
def create_new_agent(agent: AgentCreate, project_id: int, db: Session = Depends(get_db)):
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return create_agent(db, project_id, agent)

@router.get("/{project_id}", response_model=list[AgentOut])
def get_agents_for_project(project_id: int, db: Session = Depends(get_db)):
    agents = db.query(Agent).filter(Agent.project_id == project_id).all()
    return agents
