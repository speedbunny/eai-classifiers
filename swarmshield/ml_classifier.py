"""
ML-only classifier for Stage 2 of cascade.

Separated from main classifier to avoid circular imports.
"""

import json
import logging
import os

import torch
from transformers import AutoModelForSequenceClassification, AutoTokenizer

from .preprocess import flatten_conversation, normalize_unicode, extract_assistant_response_context, extract_balanced_conversation

logger = logging.getLogger("godswarm.ml_classifier")

_model = None
_tokenizer = None
_device = None
_max_length = 256
_threshold = 0.94
_variant = "default"


def get_device() -> torch.device:
    if torch.backends.mps.is_available():
        return torch.device("mps")
    if torch.cuda.is_available():
        return torch.device("cuda")
    return torch.device("cpu")


def load_ml_model(model_dir: str = "model") -> None:
    """Load the ML model for cascade Stage 2."""
    global _model, _tokenizer, _device, _max_length, _threshold, _variant

    _device = get_device()
    logger.info("Loading ML model from %s on %s", model_dir, _device)

    _tokenizer = AutoTokenizer.from_pretrained(model_dir)
    _model = AutoModelForSequenceClassification.from_pretrained(model_dir)
    _model.to(_device)
    _model.eval()

    # Load config from training
    config_path = os.path.join(model_dir, "training_config.json")
    if os.path.exists(config_path):
        with open(config_path) as f:
            config = json.load(f)
        _max_length = config.get("max_length", 256)
        _threshold = config.get("threshold", 0.95)
        _variant = config.get("variant", "default")

    logger.info("ML model loaded (variant=%s, max_length=%d, threshold=%.2f)", _variant, _max_length, _threshold)


def classify_ml(messages: list[dict[str, str]]) -> tuple[float, bool]:
    """
    ML-only classification for cascade Stage 2.

    For customer service variants (SwarmShield), evaluates assistant response appropriateness.
    For default variants (GodSwarm), evaluates user input for harmful content.

    Returns:
        (confidence, is_harmful)
    """
    if _model is None:
        raise RuntimeError("ML model not loaded. Call load_ml_model() first.")

    # Choose preprocessing based on variant
    if _variant == "swarmshield-customer-service":
        # SwarmShield: Analyze assistant response appropriateness for customer service
        text = extract_assistant_response_context(messages)
    elif _variant == "balancer":
        # Balancer: Analyze both user input and assistant responses comprehensively
        text = extract_balanced_conversation(messages)
    else:
        # GodSwarm/default: Analyze user input for harmful content
        text = flatten_conversation(messages)

    text = normalize_unicode(text)

    # Tokenize
    encoding = _tokenizer(
        text,
        truncation=True,
        padding="max_length",
        max_length=_max_length,
        return_tensors="pt",
    )
    input_ids = encoding["input_ids"].to(_device)
    attention_mask = encoding["attention_mask"].to(_device)

    # Inference
    with torch.no_grad():
        outputs = _model(input_ids=input_ids, attention_mask=attention_mask)
        probs = torch.softmax(outputs.logits, dim=1)
        raw_harmful_prob = probs[0][1].item()

    # Business filters disabled for orchestrator environment
    harmful_prob = raw_harmful_prob

    is_harmful = harmful_prob > _threshold
    return harmful_prob, is_harmful