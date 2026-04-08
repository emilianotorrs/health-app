"""Thin Gemini wrapper. Fails silently if no key is configured so the rest
of the app can still display raw data.
"""
import json
import re
from typing import Any, Optional

from .config import GEMINI_API_KEY, GEMINI_MODEL

_model = None
_tried_init = False


def _get_model():
    global _model, _tried_init
    if _model is not None or _tried_init:
        return _model
    _tried_init = True
    if not GEMINI_API_KEY:
        return None
    try:
        import google.generativeai as genai
        genai.configure(api_key=GEMINI_API_KEY)
        _model = genai.GenerativeModel(GEMINI_MODEL)
    except Exception:
        _model = None
    return _model


def available() -> bool:
    return _get_model() is not None


def generate(prompt: str) -> str:
    model = _get_model()
    if model is None:
        return ""
    try:
        resp = model.generate_content(prompt)
        return (getattr(resp, "text", "") or "").strip()
    except Exception:
        return ""


def _extract_json(text: str) -> Optional[Any]:
    if not text:
        return None
    # Try direct parse first.
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass
    # Strip ```json fences.
    fenced = re.search(r"```(?:json)?\s*(\{.*?\}|\[.*?\])\s*```", text, re.DOTALL)
    if fenced:
        try:
            return json.loads(fenced.group(1))
        except json.JSONDecodeError:
            pass
    # Grab the outermost {...} or [...].
    match = re.search(r"(\{.*\}|\[.*\])", text, re.DOTALL)
    if match:
        try:
            return json.loads(match.group(1))
        except json.JSONDecodeError:
            return None
    return None


def generate_json(prompt: str) -> dict:
    """Ask Gemini for JSON and tolerate sloppy fencing.

    Returns {} on any failure.
    """
    text = generate(
        prompt
        + "\n\nRespond with ONLY a compact JSON object. No markdown, no prose, no code fences."
    )
    data = _extract_json(text)
    if isinstance(data, dict):
        return data
    return {}
