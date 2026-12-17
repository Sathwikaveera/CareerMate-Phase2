"""
CareerMate Phase 2 - Intent Recognition

Local keyword/phrase-based intent detection.
No external AI API is used.
"""

import re


INTENTS = {
    "greeting": [
        "hello", "hi", "hey", "good morning", "good afternoon",
        "good evening"
    ],
    "resume_review": [
        "review my resume", "improve my resume", "resume tips",
        "resume format", "resume sections", "cv", "resume"
    ],
    "job_match": [
        "job match", "match my resume", "job description",
        "matching score", "resume match", "skill match",
        "compare my resume"
    ],
    "skills": [
        "skills", "skill", "technical skills", "learn",
        "skill gap", "missing skills", "programming",
        "python", "java", "sql", "database", "dsa",
        "data structures", "web development", "developer skills"
    ],
    "roadmap": [
        "roadmap", "career path", "learning path",
        "how to become", "what should i study",
        "steps to become", "career plan"
    ],
    "interview": [
        "interview", "interview questions", "hr round",
        "technical round", "placement preparation",
        "prepare for placements"
    ],
    "help": [
        "help", "what can you do", "options", "your features"
    ]
}


WHY_PHRASES = [
    "why", "explain", "how did you decide", "which rule",
    "give the reason", "what is the reason", "why is that"
]


def normalize_text(message):
    """Lowercase text, remove punctuation and normalize whitespace."""
    message = str(message or "").lower().strip()
    message = re.sub(r"[^a-z0-9\s]", " ", message)
    return re.sub(r"\s+", " ", message).strip()


def _contains_phrase(text, phrase):
    """Match whole words/phrases, not substrings inside other words."""
    phrase = normalize_text(phrase)
    if not phrase:
        return False

    pattern = r"(?<!\w)" + re.escape(phrase) + r"(?!\w)"
    return re.search(pattern, text) is not None


def recognize_intent(message):
    """Return a detected intent or 'unknown'."""
    text = normalize_text(message)

    if not text:
        return "unknown"

    if any(_contains_phrase(text, phrase) for phrase in WHY_PHRASES):
        return "why"

    # More specific topics are checked before generic greetings.
    priority = [
        "job_match",
        "resume_review",
        "roadmap",
        "interview",
        "skills",
        "help",
        "greeting"
    ]

    for intent in priority:
        for keyword in INTENTS[intent]:
            if _contains_phrase(text, keyword):
                return intent

    return "unknown"


def get_intent_details(message):
    """Return intent information useful for debugging and tests."""
    intent = recognize_intent(message)

    return {
        "message": message,
        "normalized_message": normalize_text(message),
        "intent": intent,
        "recognized": intent != "unknown"
    }
