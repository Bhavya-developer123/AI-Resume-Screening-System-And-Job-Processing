import os
import shutil
import tempfile
from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel
from app.services.resume_parser import ResumeParser
from app.services.text_preprocessor import TextPreprocessor
from app.services.skill_extractor import SkillExtractor
from app.services.skill_normalizer import SkillNormalizer
from app.services.resume_information_extractor import ResumeInformationExtractor
from app.services.job_description_processor import JobDescriptionProcessor
from app.services.tfidf_service import TFIDFService
from app.services.similarity_service import SimilarityService
from app.services.semantic_embedding_service import SemanticEmbeddingService
from app.services.skill_matching_service import SkillMatchingService
app = FastAPI(
    title="AI Resume Screening Service",
    description="AI service for resume processing and job matching",
    version="1.0.0"
)

resume_parser = ResumeParser()
text_preprocessor = TextPreprocessor()
skill_extractor = SkillExtractor()
skill_normalizer = SkillNormalizer()
resume_information_extractor = ResumeInformationExtractor()
job_description_processor = JobDescriptionProcessor()
tfidf_service = TFIDFService()
similarity_service = SimilarityService()
semantic_embedding_service = SemanticEmbeddingService()
skill_matching_service = SkillMatchingService()
class PreprocessRequest(BaseModel):
    text: str

class SkillExtractionRequest(BaseModel):
    text: str

class SkillNormalizationRequest(BaseModel):
    skills: list[str]

class ResumeInformationRequest(BaseModel):
    text: str

class JobDescriptionRequest(BaseModel):
    text: str
class TFIDFRequest(BaseModel):
    documents: list[str]
class SimilarityRequest(BaseModel):
    resume_text: str
    job_text: str
class SemanticSimilarityRequest(BaseModel):
    resume_text: str
    job_text: str
class SkillMatchingRequest(BaseModel):
    resume_skills: list[str]
    required_skills: list[str]
    preferred_skills: list[str]
@app.get("/health")
def health_check():
    return {
        "status": "UP",
        "service": "AI Resume Screening Service"
    }

@app.post("/parse-resume")
async def parse_resume(file: UploadFile = File(...)):
    extension = os.path.splitext(file.filename)[1].lower()
    if extension not in [".pdf", ".docx"]:
        raise HTTPException(
            status_code=400,
            detail="Unsupported file format. Only PDF and DOCX are supported."
        )
    try:
        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=extension
        ) as temp_file:
            shutil.copyfileobj(file.file, temp_file)
            temp_file_path = temp_file.name
        text = resume_parser.parse(temp_file_path)
        return {
            "fileName": file.filename,
            "text": text
        }
    except FileNotFoundError as e:
        raise HTTPException(
            status_code=404,
            detail=str(e)
        )
    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )
    finally:
        if "temp_file_path" in locals() and os.path.exists(temp_file_path):
            os.remove(temp_file_path)

@app.post("/preprocess-text")
def preprocess_text(request: PreprocessRequest):
    try:
        result = text_preprocessor.preprocess(request.text)
        return result
    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )

@app.post("/extract-skills")
def extract_skills(request: SkillExtractionRequest):
    try:
        return skill_extractor.extract_skills(request.text)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/normalize-skills")
def normalize_skills(request: SkillNormalizationRequest):
    try:
        return skill_normalizer.normalize_skills(request.skills)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/extract-resume-info")
def extract_resume_info(request: ResumeInformationRequest):
    try:
        return resume_information_extractor.extract_information(
            request.text
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/process-job-description")
def process_job_description(request: JobDescriptionRequest):
    try:
        result = job_description_processor.process_job_description(
            request.text
        )
        return result
    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )
@app.post("/tfidf-vectorize")
def vectorize_documents(request: TFIDFRequest):

    try:
        return tfidf_service.vectorize(request.documents)

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
@app.post("/calculate-similarity")
def calculate_similarity(request: SimilarityRequest):

    try:
        return similarity_service.calculate_similarity(
            request.resume_text,
            request.job_text
        )

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
@app.post("/semantic-similarity")
def calculate_semantic_similarity(
    request: SemanticSimilarityRequest
):

    try:
        return semantic_embedding_service.calculate_semantic_similarity(
            request.resume_text,
            request.job_text
        )

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
@app.post("/match-skills")
def match_skills(request: SkillMatchingRequest):

    try:
        return skill_matching_service.match_skills(
            request.resume_skills,
            request.required_skills,
            request.preferred_skills
        )

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))