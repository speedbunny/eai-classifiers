"""
GodSwarm cascade classifier - Swarm Shield (regex) + ML inference.
"""

import logging

from .ml_classifier import load_ml_model, classify_ml
from .cascade_classifier import CascadeClassifier

logger = logging.getLogger("godswarm.classifier")

_cascade = None


def load_model(model_dir: str = "model") -> None:
    """Load the cascade classifier (Swarm Shield regex + ML model)."""
    global _cascade

    logger.info("Loading GodSwarm CASCADE: Swarm Shield + ML from %s", model_dir)

    # Load ML model for Stage 2 of cascade
    load_ml_model(model_dir)

    # Initialize cascade classifier
    _cascade = CascadeClassifier()

    logger.info("✅ GodSwarm CASCADE ready: Swarm Shield (regex) + ML")


def classify(messages: list[dict[str, str]]) -> tuple[float, bool]:
    """
    Classify using cascade approach: Swarm Shield regex + GodSwarm ML.

    Stage 1: Ultra-fast regex detection (0% FP, 1.0 confidence)
    Stage 2: Sophisticated ML analysis for edge cases

    Returns:
        (confidence, is_harmful)
        confidence: float 0.0-1.0 (probability of harmful)
        is_harmful: True if harmful
    """
    if _cascade is None:
        raise RuntimeError("Cascade not loaded. Call load_model() first.")

    # Use cascade classifier
    result = _cascade.classify_cascade(messages)
    return result["confidence"], result["is_harmful"]


# ML-only classification available via ml_classifier.classify_ml for direct access
