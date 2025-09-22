from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware

# Import your routers (replace with actual router imports)
from routers import auth, users, projects, chat, agents

app = FastAPI()

# CORS settings (update origins as needed)
origins = [
    "http://localhost:3000",
    # Add frontend production URL here when deployed
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount React build folder to serve frontend static files
app.mount("/", StaticFiles(directory="../frontend-new/build", html=True), name="frontend")

# Include API routers
app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(users.router, prefix="/users", tags=["users"])
app.include_router(projects.router, prefix="/projects", tags=["projects"])
app.include_router(chat.router, prefix="/chat", tags=["chat"])
app.include_router(agents.router, prefix="/agents", tags=["agents"])

@app.get("/api/health")
async def health_check():
    return {"status": "OK"}
