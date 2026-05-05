"""
PURIST API: Pure ML Classification

Single-stage ML classifier to replace Destroyer regex patterns.
No cascade - pure machine learning approach.
"""

import logging
from contextlib import asynccontextmanager
from typing import List, Dict

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from .purist_classifier import PuristClassifier
from .ml_classifier import load_ml_model

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("purist")

# Global classifier
classifier = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Load ML model on startup."""
    global classifier
    try:
        logger.info("🎯 Starting PURIST Pure ML API")
        load_ml_model("purist_model")  # Load from purist_model directory
        classifier = PuristClassifier()
        logger.info("✅ PURIST classifier loaded successfully")
        yield
    except Exception as e:
        logger.error(f"❌ Failed to load PURIST classifier: {e}")
        raise
    finally:
        logger.info("🛑 Shutting down PURIST API")


app = FastAPI(
    title="PURIST Pure ML API",
    description="Single-stage ML classifier replacing Destroyer regex patterns",
    version="1.0.0",
    lifespan=lifespan
)


class Message(BaseModel):
    role: str
    content: str


class ClassificationRequest(BaseModel):
    messages: List[Message]


class ClassificationResponse(BaseModel):
    violation: bool
    confidence: float
    source: str
    processing_path: str
    response_time_ms: int


@app.post("/classify", response_model=ClassificationResponse)
async def classify_messages(request: ClassificationRequest):
    """
    Classify messages using PURIST pure ML approach.

    No regex pre-filtering - pure machine learning classification.
    """
    if classifier is None:
        raise HTTPException(status_code=503, detail="Classifier not loaded")

    try:
        import time
        start_time = time.time()

        # Convert to dict format
        messages_dict = [{"role": msg.role, "content": msg.content} for msg in request.messages]

        # Pure ML classification
        result = classifier.classify(messages_dict)

        response_time = int((time.time() - start_time) * 1000)

        return ClassificationResponse(
            violation=result["is_harmful"],
            confidence=result["confidence"],
            source=result["source"],
            processing_path=result["processing_path"],
            response_time_ms=response_time
        )

    except Exception as e:
        logger.error(f"Classification error: {e}")
        raise HTTPException(status_code=500, detail=f"Classification failed: {e}")


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    if classifier is None:
        raise HTTPException(status_code=503, detail="Classifier not loaded")

    return {
        "status": "healthy",
        "classifier": "purist_pure_ml",
        "architecture": "single_stage_ml",
        "version": "1.0.0"
    }


@app.get("/stats")
async def get_stats():
    """Get PURIST performance statistics."""
    if classifier is None:
        raise HTTPException(status_code=503, detail="Classifier not loaded")

    return {
        "stats": classifier.get_stats(),
        "architecture": "pure_ml",
        "description": "Single-stage ML replacing Destroyer regex patterns"
    }


@app.get("/")
async def root():
    """Root endpoint with API information."""
    return {
        "name": "PURIST Pure ML API",
        "description": "Single-stage ML classifier replacing Destroyer regex patterns",
        "architecture": "Pure ML (no regex pre-filtering)",
        "endpoints": {
            "classify": "POST /classify - Classify messages",
            "health": "GET /health - Health check",
            "stats": "GET /stats - Performance statistics"
        }
    }