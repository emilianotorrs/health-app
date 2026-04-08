"""External data sources. All free, all no-account-needed except NewsAPI."""
from typing import Any, Dict, List

import httpx

_UA = "HealthScan/0.1 (https://github.com/emilianotorrs/health-app)"
_TIMEOUT = 15.0

_OFF_PRODUCT = "https://world.openfoodfacts.org/api/v2/product/{barcode}.json"
_OFF_SEARCH = "https://world.openfoodfacts.org/cgi/search.pl"
_FDA_RECALLS = "https://api.fda.gov/food/enforcement.json"
_NEWSAPI = "https://newsapi.org/v2/everything"


def _get(url: str, **kwargs) -> Dict[str, Any]:
    headers = kwargs.pop("headers", {})
    headers.setdefault("User-Agent", _UA)
    try:
        r = httpx.get(url, timeout=_TIMEOUT, headers=headers, **kwargs)
        if r.status_code != 200:
            return {}
        return r.json()
    except Exception:
        return {}


def _normalize_off(p: Dict[str, Any]) -> Dict[str, Any]:
    """Flatten an OpenFoodFacts product dict to the fields we care about."""
    ingredients: List[str] = []
    for ing in p.get("ingredients") or []:
        name = (ing.get("text") or "").strip()
        if name:
            ingredients.append(name)
    if not ingredients:
        raw = p.get("ingredients_text") or p.get("ingredients_text_en") or ""
        for chunk in raw.replace(";", ",").split(","):
            cleaned = chunk.strip(" .()[]")
            if cleaned and len(cleaned) <= 80:
                ingredients.append(cleaned)

    brand = (p.get("brands") or "").split(",")[0].strip()
    return {
        "barcode": p.get("code") or p.get("_id") or "",
        "name": (p.get("product_name") or p.get("product_name_en") or "Unknown product").strip(),
        "brand": brand,
        "image": p.get("image_front_url") or p.get("image_url") or "",
        "ingredients": ingredients[:25],
        "nutriscore": (p.get("nutriscore_grade") or "").upper(),
        "nova": p.get("nova_group"),
    }


def fetch_product_by_barcode(barcode: str) -> Dict[str, Any]:
    barcode = (barcode or "").strip()
    if not barcode.isdigit() or not (6 <= len(barcode) <= 14):
        return {}
    data = _get(_OFF_PRODUCT.format(barcode=barcode))
    if not data or data.get("status") != 1:
        return {}
    return _normalize_off(data.get("product") or {})


def search_products(query: str, limit: int = 5) -> List[Dict[str, Any]]:
    query = (query or "").strip()
    if not query:
        return []
    data = _get(
        _OFF_SEARCH,
        params={
            "search_terms": query,
            "search_simple": 1,
            "action": "process",
            "json": 1,
            "page_size": limit,
        },
    )
    products = (data or {}).get("products") or []
    out = []
    for p in products:
        if not p.get("product_name"):
            continue
        out.append(_normalize_off(p))
    return out


def fetch_fda_recalls(brand: str, limit: int = 5) -> List[Dict[str, Any]]:
    brand = (brand or "").strip()
    if not brand:
        return []
    data = _get(
        _FDA_RECALLS,
        params={"search": f'recalling_firm:"{brand}"', "limit": limit},
    )
    results = (data or {}).get("results") or []
    return [
        {
            "reason": (r.get("reason_for_recall") or "").strip(),
            "date": (r.get("recall_initiation_date") or "").strip(),
            "status": (r.get("status") or "").strip(),
        }
        for r in results
    ]


def fetch_newsapi(brand: str, api_key: str, limit: int = 5) -> List[Dict[str, Any]]:
    brand = (brand or "").strip()
    if not brand or not api_key:
        return []
    data = _get(
        _NEWSAPI,
        params={
            "q": f'"{brand}" (recall OR scandal OR lawsuit OR investigation OR contamination)',
            "language": "en",
            "sortBy": "publishedAt",
            "pageSize": limit,
            "apiKey": api_key,
        },
    )
    articles = (data or {}).get("articles") or []
    return [
        {
            "title": (a.get("title") or "").strip(),
            "url": (a.get("url") or "").strip(),
            "source": ((a.get("source") or {}).get("name") or "").strip(),
        }
        for a in articles
    ]
