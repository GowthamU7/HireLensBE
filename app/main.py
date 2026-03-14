from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routes import upload,analyze

app = FastAPI(title="AI Resume Analyzer")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173","https://hire-lens-lemon.vercel.app"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(upload.router, prefix="/api")
app.include_router(analyze.router, prefix="/api")


@app.get("/")
def root():
    return {"message": "AI Resume Analyzer backend is running"}
