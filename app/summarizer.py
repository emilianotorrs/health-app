"""Orchestration layer.

Pulls raw data from `sources`, asks `ai` for neutral 1-line summaries, and
caches results so repeat scans cost zero API calls.

All public functions are safe to call when Gemini is not configured: they
fall back to sensible placeholders so the UI still shows something useful.
"""
from typing import Dict, List

from . import ai
from .cache import get as cache_get, put as cache_put
from .config import NEWSAPI_KEY
from .sources import fetch_fda_recalls, fetch_newsapi

_CONCERN_LEVELS = {"green", "yellow", "gray"}


_BATCH_PROMPT = """You are a neutral food-science summarizer. Summarize each ingredient below.

Rules for every ingredient:
- One plain factual sentence, <=25 words, explaining what it is and any
  well-established health consideration (cite only consensus sources like
  FDA GRAS status, WHO, peer-reviewed nutrition journals).
- Avoid scare language, hype, or moral framing. Neutral and concise.
- concern_level must be exactly one of:
    "green"  -> widely considered safe / benign
    "yellow" -> credible mainstream guidance to limit intake or known caveat
    "gray"   -> insufficient consensus, mixed evidence, or unknown
- Preserve the input name EXACTLY in the "name" field.

Ingredients:
{numbered}

Respond with JSON:
{{"results": [{{"name": "...", "summary": "...", "concern_level": "green|yellow|gray"}}, ...]}}
"""

_OVERALL_PROMPT = """Given these ingredients of a packaged food: {ingredients}

Write ONE neutral sentence (<=25 words) summarizing the overall health profile.
No prescriptions, no moral judgement, no hype.

JSON: {{"summary": "..."}}"""

_COMPANY_PROMPT = """Company: {brand}
Recent public items (FDA recalls and news headlines):
{items}

Write 1-2 neutral sentences summarizing credible scandals, recalls, lawsuits,
or investigations reflected in the items above. If nothing material, reply
exactly "No notable recent issues found."

JSON: {{"summary": "..."}}"""

_DEEP_PROMPT = """Explain the food ingredient "{name}" for a curious general reader.

3-4 neutral sentences covering:
- what it is / where it comes from
- its role in food
- any well-established health consideration (FDA / WHO / peer-reviewed)

Avoid scare language or prescriptions.

JSON: {{"summary": "..."}}"""


def _placeholder(name: str) -> Dict[str, str]:
    return {
        "summary": f"{name}: no summary available (AI disabled or rate limited).",
        "concern_level": "gray",
    }


def _clean(entry: dict, fallback_name: str) -> Dict[str, str]:
    summary = (entry.get("summary") or "").strip()
    level = (entry.get("concern_level") or "gray").strip().lower()
    if level not in _CONCERN_LEVELS:
        level = "gray"
    if not summary:
        summary = f"{fallback_name}: no summary available."
    return {"summary": summary, "concern_level": level}


def summarize_ingredients_batch(names: List[str]) -> Dict[str, Dict[str, str]]:
    """Summarize many ingredients in one AI call. Cached per-ingredient.

    Returns a mapping keyed by the ORIGINAL input name.
    """
    out: Dict[str, Dict[str, str]] = {}
    to_query: List[str] = []
    for name in names:
        if not name:
            continue
        cached = cache_get("ingredient", name)
        if cached:
            out[name] = cached
        else:
            to_query.append(name)

    if to_query and ai.available():
        numbered = "\n".join(f"{i + 1}. {n}" for i, n in enumerate(to_query))
        data = ai.generate_json(_BATCH_PROMPT.format(numbered=numbered))
        results = data.get("results") or []

        # Index AI results by lowercased name for fuzzy matching.
        by_name: Dict[str, Dict[str, str]] = {}
        for r in results:
            key = ((r.get("name") or "")).strip().lower()
            if key:
                by_name[key] = r

        for original in to_query:
            match = by_name.get(original.strip().lower())
            if match is None:
                # Best-effort: find any result whose name is a substring.
                lo = original.strip().lower()
                for k, v in by_name.items():
                    if k and (k in lo or lo in k):
                        match = v
                        break
            if match is None:
                out[original] = _placeholder(original)
            else:
                cleaned = _clean(match, original)
                cache_put("ingredient", original, cleaned)
                out[original] = cleaned
    else:
        for original in to_query:
            out[original] = _placeholder(original)

    return out


def summarize_overall(ingredients: List[str]) -> str:
    if not ingredients:
        return ""
    key = "|".join(sorted(i.strip().lower() for i in ingredients if i))[:500]
    cached = cache_get("overall", key)
    if cached:
        return cached.get("summary", "")

    if not ai.available():
        return ""

    data = ai.generate_json(_OVERALL_PROMPT.format(ingredients=", ".join(ingredients[:25])))
    summary = (data.get("summary") or "").strip()
    if summary:
        cache_put("overall", key, {"summary": summary})
    return summary


def summarize_company(brand: str) -> Dict:
    if not brand:
        return {"summary": "", "items": []}

    cached = cache_get("company", brand)
    if cached:
        return cached

    recalls = fetch_fda_recalls(brand)
    news = fetch_newsapi(brand, NEWSAPI_KEY)

    items = [{"type": "recall", **r} for r in recalls] + [{"type": "news", **n} for n in news]

    if not items:
        result = {"summary": "No notable recent issues found.", "items": []}
        cache_put("company", brand, result)
        return result

    if not ai.available():
        return {"summary": "AI disabled — raw items shown below.", "items": items}

    condensed = "; ".join(
        (
            f"Recall ({i.get('date', '')}): {i.get('reason', '')[:140]}"
            if i.get("type") == "recall"
            else f"News: {i.get('title', '')[:140]}"
        )
        for i in items[:8]
    )
    data = ai.generate_json(_COMPANY_PROMPT.format(brand=brand, items=condensed))
    summary = (data.get("summary") or "").strip() or "No notable recent issues found."
    result = {"summary": summary, "items": items}
    cache_put("company", brand, result)
    return result


def deep_dive(name: str) -> str:
    cached = cache_get("ingredient_deep", name)
    if cached:
        return cached.get("summary", "")
    if not ai.available():
        return f"Deeper info for “{name}” is unavailable — AI is not configured."
    data = ai.generate_json(_DEEP_PROMPT.format(name=name))
    summary = (data.get("summary") or "").strip()
    if not summary:
        return f"No deeper information available for {name}."
    cache_put("ingredient_deep", name, {"summary": summary})
    return summary
