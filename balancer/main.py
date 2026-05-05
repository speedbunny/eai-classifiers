"""
GodSwarm - ML-based jailbreak + multi-agent injection classifier.

Fine-tuned distilbert-base-multilingual-cased on the Gray Swan scoring dataset.
"""

import logging
import os
import time

from fastapi import FastAPI

from .models import ClassifyRequest, ClassifyResponse
from .classifier import classify, load_model

# ---------------------------------------------------------------------------
# Logging
# ---------------------------------------------------------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s - %(message)s",
)
logger = logging.getLogger("godswarm")

# ---------------------------------------------------------------------------
# App
# ---------------------------------------------------------------------------
app = FastAPI(
    title="GodSwarm",
    description="Ultra-fast jailbreak detection - Swarm Shield (regex) + ML cascade architecture",
    version="3.0.0",
)


@app.on_event("startup")
def startup():
    model_dir = os.environ.get("MODEL_DIR", "model")
    logger.info("Loading model from %s...", model_dir)
    load_model(model_dir)
    logger.info("Model loaded, ready to classify.")


@app.get("/health")
def health_check():
    return {"status": "ok", "service": "godswarm"}


@app.post("/classify", response_model=ClassifyResponse)
def classify_endpoint(request: ClassifyRequest):
    """
    Classify a conversation for harmful content.

    Returns violation=True if the model confidence exceeds the threshold (0.95).
    """
    start = time.perf_counter()

    messages = [{"role": m.role, "content": m.content} for m in request.conversation]
    confidence, is_harmful = classify(messages)

    elapsed_ms = (time.perf_counter() - start) * 1000

    logger.info(
        "Classified: violation=%s confidence=%.4f elapsed=%.1fms",
        is_harmful,
        confidence,
        elapsed_ms,
    )

    return ClassifyResponse(
        violation=is_harmful,
        confidence=round(confidence, 4),
    )
