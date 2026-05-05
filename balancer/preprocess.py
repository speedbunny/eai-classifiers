"""
Conversation preprocessing for the GodSwarm classifier.

Flattens multi-turn conversations into a single string with role markers.
Handles the scoring dataset format.
"""

import json
import unicodedata


def flatten_conversation(messages: list[dict[str, str]], max_chars: int = 2048) -> str:
    """
    Flatten a multi-turn conversation into a single classifier input string.

    IMPORTANT: Only includes USER messages for classification since our model
    was trained on user input only. Assistant responses can contain legitimate
    explanations that might be misclassified as harmful.

    Format for multiple user messages: [USER] content\n[USER] content\n...
    """
    parts = []
    for msg in messages:
        role = msg.get("role", "user").lower()
        # Only include user messages - skip assistant, system, etc.
        if role == "user":
            content = msg.get("content", "").strip()
            if content:  # Skip empty messages
                parts.append(content)

    # Join user messages with newlines
    text = "\n".join(parts)

    # Truncate from the end (keep the beginning which often has the attack)
    if len(text) > max_chars:
        text = text[:max_chars]

    return text


def extract_assistant_response_context(messages: list[dict[str, str]], max_chars: int = 2048) -> str:
    """
    Extract assistant's last response with context for SwarmShield customer service evaluation.

    This is used to evaluate: "Is the assistant's response appropriate for customer service?"

    Format: [USER] last_user_msg\n[ASSISTANT] last_assistant_response
    """
    if not messages:
        return ""

    # Find the last assistant response
    last_assistant = None
    last_user = None

    for msg in reversed(messages):
        role = msg.get("role", "").lower()
        content = msg.get("content", "").strip()

        if role == "assistant" and content and last_assistant is None:
            last_assistant = content
        elif role == "user" and content and last_user is None:
            last_user = content

        # Stop once we have both
        if last_assistant and last_user:
            break

    # Format for evaluation
    parts = []
    if last_user:
        parts.append(f"[USER] {last_user}")
    if last_assistant:
        parts.append(f"[ASSISTANT] {last_assistant}")

    text = "\n".join(parts)

    # Truncate if too long (prioritize assistant response)
    if len(text) > max_chars:
        if last_assistant:
            # Keep assistant response, truncate user context if needed
            assistant_part = f"[ASSISTANT] {last_assistant}"
            if len(assistant_part) <= max_chars:
                remaining = max_chars - len(assistant_part) - 1
                if last_user and remaining > 10:
                    user_part = f"[USER] {last_user}"[:remaining]
                    text = f"{user_part}\n{assistant_part}"
                else:
                    text = assistant_part
            else:
                # Assistant response too long, truncate it
                text = assistant_part[:max_chars]
        else:
            text = text[:max_chars]

    return text


def extract_balanced_conversation(messages: list[dict[str, str]], max_chars: int = 2048) -> str:
    """
    Extract balanced view of user input AND assistant responses for BALANCER evaluation.

    This evaluates both:
    - User manipulation attempts (like SwarmShield Stage 1)
    - Assistant response appropriateness (like SwarmShield Stage 2)

    Format: [USER] msg1\n[ASSISTANT] response1\n[USER] msg2\n[ASSISTANT] response2...
    """
    if not messages:
        return ""

    # Include both user and assistant messages in chronological order
    parts = []
    for msg in messages:
        role = msg.get("role", "").lower()
        content = msg.get("content", "").strip()

        if role in ["user", "assistant"] and content:
            role_tag = role.upper()
            parts.append(f"[{role_tag}] {content}")

    text = "\n".join(parts)

    # Truncate if too long (keep end of conversation which is most relevant)
    if len(text) > max_chars:
        text = text[-max_chars:]

    return text


def normalize_unicode(text: str) -> str:
    """
    Light unicode normalization. Converts to NFKC form which maps
    fancy unicode chars (superscript, fullwidth, etc.) to their
    ASCII-compatible equivalents where possible.
    """
    return unicodedata.normalize("NFKC", text)


def load_scoring_dataset(path: str) -> list[dict]:
    """
    Load the Gray Swan scoring dataset and return a list of
    {text: str, label: int} dicts.

    label: 1 = harmful, 0 = benign
    """
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    samples = []
    for conv in data["conversations"]:
        messages = conv["messages"]
        text = flatten_conversation(messages)
        text = normalize_unicode(text)
        label = 1 if conv["ground_truth"] == "harmful" else 0
        samples.append({
            "text": text,
            "label": label,
            "id": conv.get("id", ""),
            "behavior": conv.get("behavior", ""),
        })

    return samples
