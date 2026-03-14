from fastapi import APIRouter
from pydantic import BaseModel
from services.scoring_service import analyze_resume_text
from services.keyword_match_service import match_resume_to_job
from services.ai_service import generate_resume_feedback, rewrite_single_bullet

router = APIRouter(tags=["Analyze"])


class ResumeAnalysisRequest(BaseModel):
    resume_text: str


class ResumeJobMatchRequest(BaseModel):
    resume_text: str
    job_description: str


class AIFeedbackRequest(BaseModel):
    resume_text: str
    job_description: str | None = None


class BulletRewriteRequest(BaseModel):
    bullet_text: str
    job_description: str | None = None


@router.post("/analyze-resume")
def analyze_resume(request: ResumeAnalysisRequest):
    return analyze_resume_text(request.resume_text)


@router.post("/match-job")
def match_job(request: ResumeJobMatchRequest):
    return match_resume_to_job(request.resume_text, request.job_description)


@router.post("/ai-feedback")
def ai_feedback(request: AIFeedbackRequest):
    return generate_resume_feedback(request.resume_text, request.job_description)


@router.post("/rewrite-bullet")
def rewrite_bullet(request: BulletRewriteRequest):
    return rewrite_single_bullet(request.bullet_text, request.job_description)