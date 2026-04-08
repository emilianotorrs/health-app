"""HealthScan — minimalistic Flet mobile app.

Three screens: home (search), result (summaries), ingredient detail (deep dive).
All heavy work happens on a worker thread so the UI stays responsive.
"""
import threading
from typing import Any, Dict, List, Optional

import flet as ft

from app import ai
from app.cache import init as init_cache
from app.config import GEMINI_API_KEY
from app.sources import fetch_product_by_barcode, search_products
from app.summarizer import (
    deep_dive,
    summarize_company,
    summarize_ingredients_batch,
    summarize_overall,
)

# ---------- design tokens ----------
BG = "#FAFAFA"
CARD = "#FFFFFF"
TEXT = "#212121"
MUTED = "#616161"
FAINT = "#9E9E9E"
LINE = "#E0E0E0"
ACCENT = "#2E7D32"
DANGER_BG = "#FFEBEE"
DANGER_FG = "#B71C1C"

CONCERN_COLORS = {
    "green": "#2E7D32",
    "yellow": "#F9A825",
    "gray": "#9E9E9E",
}
CONCERN_LABELS = {
    "green": "Generally safe",
    "yellow": "Limit / caveat",
    "gray": "Insufficient consensus",
}


def main(page: ft.Page):
    page.title = "HealthScan"
    page.bgcolor = BG
    page.padding = 0
    page.window_width = 420
    page.window_height = 820
    page.theme_mode = ft.ThemeMode.LIGHT

    init_cache()

    # ---------- app state ----------
    state: Dict[str, Any] = {
        "view": "home",
        "product": None,
        "overall": "",
        "ingredients_map": {},
        "company": None,
        "error": "",
        "detail_name": "",
        "detail_text": "",
    }

    # ---------- helpers ----------
    def safe_update():
        try:
            page.update()
        except Exception:
            pass

    def set_view(name: str):
        state["view"] = name
        render()

    def go_home(_=None):
        state["product"] = None
        state["overall"] = ""
        state["ingredients_map"] = {}
        state["company"] = None
        state["error"] = ""
        set_view("home")

    # ---------- actions ----------
    def do_search(query: str):
        query = (query or "").strip()
        if not query:
            return
        state["error"] = ""
        set_view("loading")

        def worker():
            product: Optional[Dict[str, Any]] = None
            if query.isdigit() and 6 <= len(query) <= 14:
                product = fetch_product_by_barcode(query)
            if not product:
                results = search_products(query, limit=1)
                product = results[0] if results else None
            if not product:
                state["error"] = f'No product found for "{query}".'
                set_view("notfound")
                return

            state["product"] = product
            overall = summarize_overall(product.get("ingredients") or [])
            ingredients_map = summarize_ingredients_batch(product.get("ingredients") or [])
            company = summarize_company(product.get("brand") or "")
            state["overall"] = overall
            state["ingredients_map"] = ingredients_map
            state["company"] = company
            set_view("result")

        threading.Thread(target=worker, daemon=True).start()

    def open_ingredient(name: str):
        state["detail_name"] = name
        state["detail_text"] = ""
        set_view("ing_loading")

        def worker():
            text = deep_dive(name)
            state["detail_text"] = text or f"No deeper information available for {name}."
            set_view("ing_detail")

        threading.Thread(target=worker, daemon=True).start()

    # ---------- shared widgets ----------
    def card(*children, padding=14) -> ft.Container:
        return ft.Container(
            content=ft.Column(list(children), spacing=6, tight=True),
            padding=padding,
            bgcolor=CARD,
            border_radius=12,
            border=ft.border.all(1, LINE),
        )

    def section_label(text: str) -> ft.Text:
        return ft.Text(
            text.upper(),
            size=10,
            weight=ft.FontWeight.W_700,
            color=FAINT,
        )

    def top_bar(title: str, on_back=None) -> ft.Row:
        left = (
            ft.IconButton(ft.Icons.ARROW_BACK, icon_color=TEXT, on_click=on_back)
            if on_back
            else ft.Container(width=40)
        )
        return ft.Row(
            [
                left,
                ft.Text(title, size=16, weight=ft.FontWeight.W_600, color=TEXT),
                ft.Container(width=40),
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        )

    # ---------- views ----------
    def home_view() -> ft.Control:
        search_field = ft.TextField(
            hint_text="Product name or barcode...",
            border_radius=12,
            bgcolor=CARD,
            border_color=LINE,
            focused_border_color=ACCENT,
            cursor_color=ACCENT,
            content_padding=16,
            autofocus=True,
            on_submit=lambda e: do_search(e.control.value),
        )
        search_btn = ft.FilledButton(
            "Search",
            icon=ft.Icons.SEARCH,
            on_click=lambda e: do_search(search_field.value or ""),
            style=ft.ButtonStyle(
                bgcolor=ACCENT,
                color=CARD,
                padding=ft.padding.symmetric(vertical=18, horizontal=24),
                shape=ft.RoundedRectangleBorder(radius=12),
            ),
        )

        pieces: List[ft.Control] = [
            ft.Container(height=60),
            ft.Text("HealthScan", size=34, weight=ft.FontWeight.W_800, color=TEXT),
            ft.Text(
                "Neutral, AI-summarized food facts.",
                size=14,
                color=MUTED,
            ),
            ft.Container(height=28),
        ]

        if not GEMINI_API_KEY:
            pieces.append(
                ft.Container(
                    content=ft.Row(
                        [
                            ft.Icon(ft.Icons.INFO_OUTLINE, color=DANGER_FG, size=18),
                            ft.Text(
                                "No GEMINI_API_KEY set. Copy .env.example to .env and paste your free key.",
                                size=12,
                                color=DANGER_FG,
                                expand=True,
                            ),
                        ],
                        spacing=8,
                    ),
                    padding=12,
                    bgcolor=DANGER_BG,
                    border_radius=10,
                )
            )
            pieces.append(ft.Container(height=14))

        pieces.extend(
            [
                search_field,
                ft.Container(height=10),
                search_btn,
                ft.Container(height=18),
                ft.Text(
                    "Try: 3017620422003  ·  Cheerios  ·  Oreo",
                    size=11,
                    color=FAINT,
                ),
            ]
        )

        return ft.Column(pieces, spacing=4)

    def loading_view(message: str = "Fetching and summarizing...") -> ft.Control:
        return ft.Column(
            [
                ft.Container(height=220),
                ft.ProgressRing(color=ACCENT, stroke_width=3),
                ft.Container(height=14),
                ft.Text(message, size=13, color=MUTED),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )

    def notfound_view() -> ft.Control:
        return ft.Column(
            [
                top_bar("Not found", on_back=go_home),
                ft.Container(height=120),
                ft.Icon(ft.Icons.SEARCH_OFF, size=56, color=FAINT),
                ft.Container(height=10),
                ft.Text(state.get("error") or "No product found.", size=15, color=MUTED),
                ft.Container(height=20),
                ft.FilledTonalButton("Back to search", on_click=go_home),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )

    def ingredient_row(name: str) -> ft.Control:
        info = state["ingredients_map"].get(name) or {
            "summary": "",
            "concern_level": "gray",
        }
        level = info.get("concern_level", "gray")
        color = CONCERN_COLORS.get(level, CONCERN_COLORS["gray"])

        return ft.Container(
            content=ft.Row(
                [
                    ft.Container(
                        width=10,
                        height=10,
                        bgcolor=color,
                        border_radius=5,
                        margin=ft.margin.only(top=6),
                    ),
                    ft.Column(
                        [
                            ft.Text(name, size=14, weight=ft.FontWeight.W_600, color=TEXT),
                            ft.Text(
                                info.get("summary", ""),
                                size=12,
                                color=MUTED,
                            ),
                        ],
                        spacing=2,
                        expand=True,
                    ),
                    ft.Icon(ft.Icons.CHEVRON_RIGHT, color=FAINT),
                ],
                vertical_alignment=ft.CrossAxisAlignment.START,
                spacing=12,
            ),
            padding=ft.padding.symmetric(vertical=12, horizontal=14),
            bgcolor=CARD,
            border_radius=10,
            border=ft.border.all(1, LINE),
            on_click=lambda e, n=name: open_ingredient(n),
            ink=True,
        )

    def legend() -> ft.Control:
        def dot(level: str) -> ft.Control:
            return ft.Row(
                [
                    ft.Container(
                        width=8, height=8, bgcolor=CONCERN_COLORS[level], border_radius=4
                    ),
                    ft.Text(CONCERN_LABELS[level], size=10, color=FAINT),
                ],
                spacing=6,
            )

        return ft.Row(
            [dot("green"), dot("yellow"), dot("gray")],
            spacing=14,
        )

    def result_view() -> ft.Control:
        p = state["product"] or {}
        company = state["company"] or {"summary": "", "items": []}
        ingredients: List[str] = p.get("ingredients") or []

        title = ft.Column(
            [
                ft.Text(
                    p.get("name") or "Unknown product",
                    size=22,
                    weight=ft.FontWeight.W_700,
                    color=TEXT,
                ),
                ft.Text(
                    p.get("brand") or "Unknown brand",
                    size=13,
                    color=MUTED,
                ),
            ],
            spacing=2,
        )

        overall_card = card(
            section_label("Overall"),
            ft.Text(
                state.get("overall") or "Overall summary unavailable.",
                size=14,
                color=TEXT,
            ),
        )

        if ingredients:
            ing_rows = [ingredient_row(i) for i in ingredients]
            ing_block = ft.Column(
                [
                    ft.Row(
                        [
                            section_label("Ingredients"),
                            ft.Container(expand=True),
                            legend(),
                        ],
                    ),
                    ft.Container(height=6),
                    *ing_rows,
                ],
                spacing=6,
            )
        else:
            ing_block = card(
                section_label("Ingredients"),
                ft.Text("No ingredient data for this product.", size=13, color=MUTED),
            )

        company_children: List[ft.Control] = [
            section_label("Company"),
            ft.Text(
                company.get("summary") or "No company info.",
                size=13,
                color=TEXT,
            ),
        ]
        items = company.get("items") or []
        if items:
            company_children.append(ft.Container(height=6))
            company_children.append(
                ft.Text(
                    f"{len(items)} item(s) from FDA recalls / NewsAPI",
                    size=11,
                    color=FAINT,
                )
            )
        company_card = card(*company_children)

        return ft.Column(
            [
                top_bar("Result", on_back=go_home),
                ft.Container(height=6),
                title,
                ft.Container(height=10),
                overall_card,
                ft.Container(height=14),
                ing_block,
                ft.Container(height=14),
                company_card,
                ft.Container(height=20),
            ],
            spacing=4,
            scroll=ft.ScrollMode.AUTO,
            expand=True,
        )

    def ingredient_detail_view() -> ft.Control:
        name = state.get("detail_name", "")
        text = state.get("detail_text", "")

        return ft.Column(
            [
                top_bar("Ingredient", on_back=lambda _: set_view("result")),
                ft.Container(height=6),
                ft.Text(name, size=24, weight=ft.FontWeight.W_700, color=TEXT),
                ft.Container(height=14),
                card(
                    section_label("Deep dive"),
                    ft.Text(text, size=14, color=TEXT),
                ),
                ft.Container(height=14),
                ft.Text(
                    "Summary generated by AI from consensus sources "
                    "(FDA GRAS, WHO, peer-reviewed nutrition).",
                    size=11,
                    color=FAINT,
                ),
            ],
            spacing=4,
            scroll=ft.ScrollMode.AUTO,
            expand=True,
        )

    # ---------- render loop ----------
    def render():
        view_name = state.get("view", "home")
        if view_name == "home":
            body = home_view()
        elif view_name == "loading":
            body = loading_view()
        elif view_name == "ing_loading":
            body = loading_view("Looking up ingredient...")
        elif view_name == "result":
            body = result_view()
        elif view_name == "ing_detail":
            body = ingredient_detail_view()
        elif view_name == "notfound":
            body = notfound_view()
        else:
            body = home_view()

        page.controls.clear()
        page.add(
            ft.Container(
                content=body,
                padding=ft.padding.symmetric(horizontal=20, vertical=10),
                expand=True,
                bgcolor=BG,
            )
        )
        safe_update()

    render()


if __name__ == "__main__":
    ft.app(target=main)
