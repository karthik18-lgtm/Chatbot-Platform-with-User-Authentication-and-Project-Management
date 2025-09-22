from sqlalchemy.orm import Session
from models import Project
from schemas import ProjectCreate
from models import Agent
from schemas import AgentCreate

def create_project(db: Session, user_id: int, project: ProjectCreate):
    db_project = Project(title=project.title, owner_id=user_id)
    db.add(db_project)
    db.commit()
    db.refresh(db_project)
    return db_project
def create_agent(db: Session, project_id: int, agent: AgentCreate):
    db_agent = Agent(name=agent.name, project_id=project_id)
    db.add(db_agent)
    db.commit()
    db.refresh(db_agent)
    return db_agent