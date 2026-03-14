from pydantic import BaseModel


class ResumeAnalysisBase(BaseModel):
    filename: str
    extracted_text: str
    score: int | None = None


class ResumeAnalysisResponse(ResumeAnalysisBase):
    id: int

    class Config:
        from_attributes = True