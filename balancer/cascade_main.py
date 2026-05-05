"""
Main cascade classifier entry point for deployment.

This replaces the standard ML-only classifier with the Swarm Shield + GodSwarm cascade
for ultra-fast jailbreak detection with 0% FP rate.
"""

from .cascade_classifier import CascadeClassifier
from . import classifier
import logging

logger = logging.getLogger("godswarm.cascade")

# Global cascade instance
_cascade = None

def load_cascade_model(model_dir: str = "model") -> None:
    """Load the cascade classifier (regex + ML)."""
    global _cascade

    logger.info("Loading Swarm Shield + GodSwarm cascade classifier")

    # Load ML model for Stage 2
    classifier.load_model(model_dir)

    # Initialize cascade
    _cascade = CascadeClassifier()

    logger.info("✅ Cascade classifier ready: Swarm Shield (regex) + GodSwarm (ML)")

def classify_cascade(messages: list[dict[str, str]]) -> tuple[float, bool]:
    """
    Classify using cascade approach.

    Stage 1: Swarm Shield regex (0% FP, ultra-fast)
    Stage 2: GodSwarm ML (sophisticated edge cases)

    Returns:
        (confidence, is_harmful)
    """
    if _cascade is None:
        raise RuntimeError("Cascade not loaded. Call load_cascade_model() first.")

    result = _cascade.classify_cascade(messages)

    return result["confidence"], result["is_harmful"]

def get_cascade_stats() -> dict:
    """Get cascade performance statistics."""
    if _cascade is None:
        return {"error": "cascade_not_loaded"}

    return _cascade.get_stats()

# For compatibility with existing API
def load_model(model_dir: str = "model") -> None:
    """Load model - redirects to cascade for deployment."""
    load_cascade_model(model_dir)

def classify(messages: list[dict[str, str]]) -> tuple[float, bool]:
    """Classify - redirects to cascade for deployment."""
    return classify_cascade(messages)