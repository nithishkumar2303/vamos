from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import test
from routers import resume
from routers import interview

app = FastAPI(
    title="Adaptive AI Interviewer API",
    description="Backend APIs for the Adaptive AI Interviewer project.",
    version="1.0.0"
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register Routers
app.include_router(resume.router)
app.include_router(test.router)
app.include_router(interview.router)

@app.get("/")
def root():
    return {
        "message": "Welcome to Adaptive AI Interviewer API"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }