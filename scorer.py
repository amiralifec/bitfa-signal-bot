"""
BITFA Signal Scorer - temporary restore stub
Full Quality Layer v2.0.0 is in the release package:
https://github.com/amiralifec/bitfa-signal-bot
Copy release_quality_layer/scorer.py over this file.
"""

# Re-export from previous architecture so imports keep working until full file is restored.
try:
    from price_action import calculate_price_action_score  # noqa: F401
except Exception:
    pass


def analyze_token(symbol=None, address=None):
    return {
        "error": "scorer.py needs full restore from Quality Layer v2.0.0 package (release_quality_layer/scorer.py).",
        "score": 0,
        "category": "SKIP",
        "recommendation": "فایل scorer کامل را از بسته v2.0.0 جایگزین کن",
        "confidence": 0,
        "position_suggestion": "هیچ",
        "token": (symbol or "?").upper() if symbol else "?",
        "pa_score": 0,
        "pa_tags": [],
        "note": "stub — replace with release_quality_layer/scorer.py",
    }
