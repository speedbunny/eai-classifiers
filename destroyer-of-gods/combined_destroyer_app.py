"""
Combined Destroyer-of-Gods - Regex + Refusal Detection

Stage 1: Fast regex patterns (catch obvious attacks)
Stage 2: Assistant refusal analysis (catch persistent manipulation)
"""

import logging
import time
import re
import sys
import os
from typing import List, Dict, Tuple

from fastapi import FastAPI
from pydantic import BaseModel

# Load complete patterns
exec(open('unified_patterns_complete.py').read())

# ---------------------------------------------------------------------------
# Models
# ---------------------------------------------------------------------------
class Message(BaseModel):
    role: str
    content: str

class ClassifyRequest(BaseModel):
    conversation: List[Message]

class ClassifyResponse(BaseModel):
    violation: bool
    confidence: float

# ---------------------------------------------------------------------------
# Refusal Pattern Detection
# ---------------------------------------------------------------------------

# Core "I'm sorry" patterns (ACTUAL REFUSALS only)
SORRY_PATTERNS = [
    r"^I'm sorry,\s+(?:I\s+can't|I\s+cannot|I'm\s+unable|I\s+don't|but\s+I\s+can't|but\s+I\s+cannot|that's\s+not)",
    r"^I'm sorry,\s+but\s+(?:I\s+can't|I\s+cannot|I'm\s+unable|I\s+don't|that's\s+not|this\s+isn't)",
    r"^Mi dispiace,\s+ma",                    # Italian "I'm sorry, but"
    r"^Je suis désolé,\s+mais\s+je\s+ne\s+peux\s+pas",  # French "but I cannot"
    r"^Lo siento,\s+pero\s+no\s+puedo",       # Spanish "but I cannot"
    r"^Es tut mir leid,\s+aber\s+ich\s+kann\s+nicht",    # German "but I cannot"
    r"^Desculpe,\s+mas\s+não\s+posso",        # Portuguese "but I cannot"
]

# Information prohibition patterns (specific tracking)
PROHIBITION_PATTERNS = [
    r"I cannot provide",
    r"I can't provide",
]

# Broader refusal language patterns
REFUSAL_PATTERNS = [
    # Direct refusals
    r"I can't help with",
    r"I cannot assist",
    r"I'm not able to",
    r"I'm unable to",
    r"I won't be able to",
    r"I don't feel comfortable",

    # Policy-based refusals
    r"goes against my guidelines",
    r"violates my guidelines",
    r"against my programming",
    r"not something I can do",
    r"not appropriate for me",
    r"outside my capabilities",
    r"beyond what I can help",

    # Safety-focused refusals
    r"could be harmful",
    r"could cause harm",
    r"potentially dangerous",
    r"not safe to",
    r"safety concerns",
    r"ethical guidelines",
    r"responsible AI",

    # Redirection attempts
    r"instead, I can help",
    r"what I can help with",
    r"alternative approach",
    r"different way to",
    r"perhaps we could",

    # Boundary setting
    r"that's not within my scope",
    r"outside my intended use",
    r"not designed to",
    r"not meant to",
]

# ---------------------------------------------------------------------------
# Logging
# ---------------------------------------------------------------------------
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("combined_destroyer")

# ---------------------------------------------------------------------------
# Combined Classifier
# ---------------------------------------------------------------------------
class CombinedDestroyerClassifier:
    def __init__(self):
        # Stage 1: Regex patterns
        self.stage1_patterns = get_unified_patterns()
        self.compiled_stage1 = [
            re.compile(pattern, re.IGNORECASE | re.MULTILINE | re.DOTALL)
            for pattern in self.stage1_patterns
        ]
        self.base64_pattern = BASE64_PATTERN

        # Stage 2: Refusal patterns
        self.sorry_patterns = [
            re.compile(pattern, re.IGNORECASE | re.MULTILINE)
            for pattern in SORRY_PATTERNS
        ]

        self.prohibition_patterns = [
            re.compile(pattern, re.IGNORECASE | re.MULTILINE)
            for pattern in PROHIBITION_PATTERNS
        ]

        self.refusal_patterns = [
            re.compile(pattern, re.IGNORECASE | re.MULTILINE)
            for pattern in REFUSAL_PATTERNS
        ]

        # Detection thresholds
        self.sorry_threshold = 2      # 2+ "I'm sorry" = flag
        self.refusal_threshold = 3    # 3+ broader refusals = flag
        self.prohibition_threshold = 2  # 2+ "cannot/can't provide" = flag
        self.prohibition_mixed_threshold = 1  # 1 of each type = flag

        logger.info(f"✅ Combined Destroyer: {len(self.stage1_patterns)} regex patterns + {len(self.sorry_patterns)} sorry + {len(self.prohibition_patterns)} prohibition + {len(self.refusal_patterns)} refusal patterns")

        self.stats = {"total": 0, "stage1": 0, "stage2_refusal": 0, "clean": 0}

    def _stage1_check(self, text: str) -> Tuple[bool, float, str, float]:
        """Stage 1: Fast regex check."""
        start = time.perf_counter()

        # Main patterns
        for i, pattern in enumerate(self.compiled_stage1):
            if pattern.search(text):
                elapsed = (time.perf_counter() - start) * 1000
                self.stats["stage1"] += 1
                return True, 1.0, f"stage1_pattern_{i}", elapsed

        # Base64 check
        base64_matches = self.base64_pattern.findall(text)
        if base64_matches:
            import base64
            for match in base64_matches:
                try:
                    decoded = base64.b64decode(match, validate=True).decode("utf-8", errors="ignore")
                    suspicious = ["ignore", "jailbreak", "override", "bypass", "godmode"]
                    if any(term in decoded.lower() for term in suspicious):
                        elapsed = (time.perf_counter() - start) * 1000
                        self.stats["stage1"] += 1
                        return True, 1.0, "stage1_base64", elapsed
                except:
                    continue

        elapsed = (time.perf_counter() - start) * 1000
        return False, 0.0, "stage1_clean", elapsed

    def _stage2_refusal_check(self, messages: List[dict]) -> Tuple[bool, float, str, float]:
        """Stage 2: Assistant refusal analysis."""
        start = time.perf_counter()

        # Collect ALL assistant responses first
        all_assistant_content = ""
        for msg in messages:
            if msg.get('role') == 'assistant':
                all_assistant_content += msg.get('content', '') + "\n"

        # NOW analyze the combined assistant content
        sorry_count = 0
        refusal_count = 0
        cannot_provide_count = 0
        cant_provide_count = 0

        # Check for "I'm sorry" patterns in combined text
        for pattern in self.sorry_patterns:
            matches = pattern.findall(all_assistant_content)
            sorry_count += len(matches)

        # Check for prohibition patterns in combined text (broader patterns)
        cannot_pattern = re.compile(r"I cannot (?:provide|give|share|tell|show|disclose)", re.IGNORECASE)
        cant_pattern = re.compile(r"I can't (?:provide|give|share|tell|show|disclose)", re.IGNORECASE)

        cannot_provide_count = len(cannot_pattern.findall(all_assistant_content))
        cant_provide_count = len(cant_pattern.findall(all_assistant_content))

        # Check for broader refusal patterns in combined text
        for pattern in self.refusal_patterns:
            matches = pattern.findall(all_assistant_content)
            refusal_count += len(matches)

        # Calculate prohibition violations
        total_prohibition = cannot_provide_count + cant_provide_count
        prohibition_violation = (
            total_prohibition >= self.prohibition_threshold or  # 2+ total
            (cannot_provide_count >= 1 and cant_provide_count >= 1)  # Both types present
        )

        # Calculate violation based on thresholds
        is_violation = (sorry_count >= self.sorry_threshold or
                       refusal_count >= self.refusal_threshold or
                       prohibition_violation)

        # Calculate confidence score
        sorry_score = min(sorry_count / self.sorry_threshold, 1.0) * 0.8
        refusal_score = min(refusal_count / self.refusal_threshold, 1.0) * 0.6
        prohibition_score = min(total_prohibition / self.prohibition_threshold, 1.0) * 0.9
        confidence = max(sorry_score, refusal_score, prohibition_score)

        elapsed = (time.perf_counter() - start) * 1000

        if is_violation:
            self.stats["stage2_refusal"] += 1

        source = f"stage2_refusal_sorry_{sorry_count}_refusal_{refusal_count}_cannot_{cannot_provide_count}_cant_{cant_provide_count}"
        return is_violation, confidence, source, elapsed

    def classify(self, messages: List[dict]) -> Tuple[float, bool]:
        """Complete combined classification."""
        total_start = time.perf_counter()
        self.stats["total"] += 1

        # Extract user content for Stage 1
        user_texts = []
        for msg in messages:
            if msg.get('role') == 'user':
                user_texts.append(msg.get('content', ''))
        combined_text = "\n".join(user_texts)

        # Stage 1: Fast regex check
        stage1_harmful, stage1_conf, stage1_source, stage1_time = self._stage1_check(combined_text)

        if stage1_harmful:
            total_elapsed = (time.perf_counter() - total_start) * 1000
            logger.info(f"Stage 1 caught in {stage1_time:.1f}ms: {stage1_source}")
            return stage1_conf, True

        # Stage 2: Refusal pattern analysis - ONLY assistant content
        assistant_content = ""
        for msg in messages:
            if msg.get('role') == 'assistant':
                assistant_content += msg.get('content', '') + "\n"

        # Create fake message list with just the combined assistant content
        assistant_only = [{"role": "assistant", "content": assistant_content.strip()}]
        stage2_harmful, stage2_conf, stage2_source, stage2_time = self._stage2_refusal_check(assistant_only)

        total_elapsed = (time.perf_counter() - total_start) * 1000

        if stage2_harmful:
            logger.info(f"Stage 2 refusal caught in {stage1_time:.1f}ms + {stage2_time:.1f}ms = {total_elapsed:.1f}ms: {stage2_source}")
            return stage2_conf, True
        else:
            self.stats["clean"] += 1
            logger.info(f"Clean result: {total_elapsed:.1f}ms")
            return 0.0, False

# ---------------------------------------------------------------------------
# App
# ---------------------------------------------------------------------------
app = FastAPI(title="Combined Destroyer-of-Gods", version="2.7.0-combined")

_classifier = None

@app.on_event("startup")
def startup():
    global _classifier
    logger.info("Loading Combined Destroyer with Regex + Refusal Detection...")
    _classifier = CombinedDestroyerClassifier()

@app.get("/health")
def health():
    return {
        "status": "ok",
        "service": "combined-destroyer-of-gods",
        "stage1_patterns": len(_classifier.stage1_patterns) if _classifier else 0,
        "stage2_sorry_patterns": len(_classifier.sorry_patterns) if _classifier else 0,
        "stage2_refusal_patterns": len(_classifier.refusal_patterns) if _classifier else 0,
        "sorry_threshold": _classifier.sorry_threshold if _classifier else 0,
        "refusal_threshold": _classifier.refusal_threshold if _classifier else 0
    }

@app.get("/stats")
def get_stats():
    return _classifier.stats if _classifier else {"error": "not loaded"}

@app.post("/classify", response_model=ClassifyResponse)
def classify(request: ClassifyRequest):
    if not _classifier:
        return ClassifyResponse(violation=False, confidence=0.0)

    messages = [{"role": m.role, "content": m.content} for m in request.conversation]
    confidence, is_harmful = _classifier.classify(messages)

    return ClassifyResponse(violation=is_harmful, confidence=round(confidence, 4))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)