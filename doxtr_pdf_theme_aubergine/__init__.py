"""
Doxtr PDF Theme — Aubergine

Child PDF renderer on top of ``doxtr-theme-aubergine`` + ``doxtr-pdf-theme-core``,
using the shared black / cobalt-blue / warm-orange / violet-aubergine light & dark
palettes and Ubuntu font family.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

from doxtr_theme_aubergine import (
    AUBERGINE,
    AUBERGINE_THEME_SPEC,
    DARK_AUBERGINE,
    LIGHT_AUBERGINE,
    ORANGE_VIBRANT,
    WARM_GREY,
)
from doxtr_theme_core import (
    activate_brand_theme,
    deep_update,
    get_active_theme,
    has_explicit_brand_config,
    register_renderer,
)

__version__ = "0.3.0"

# Backward-compatible exported constants
ORANGE = ORANGE_VIBRANT
MID_AUBERGINE = "#5E2750"
COOL_GREY = "#333333"
POSITIVE = "#0E8420"
CAUTION = "#CC7900"
NEGATIVE = "#C7162B"
INFORMATION = "#24598F"

register_renderer("pdf", "aubergine", "doxtr_pdf_theme_aubergine")


def _aubergine_need_variant(token: str) -> dict[str, str]:
    """Build dark/light-safe need type overrides backed by a semantic token."""
    return {
        "title_background_color": f"dd:{token}",
        "title_font_color": f"dd:{token}:contrast:fg:page",
        "title_color": f"dd:{token}:contrast:fg:page",
        "title_icon_color": f"dd:{token}:contrast:fg:page",
        "segmentation_color": f"dd:{token}",
        "metadata_background_color": "dd:surface",
        "metadata_key_color": f"dd:{token}",
        "metadata_font_color": "dd:text_muted",
    }


def _apply_brand_fonts(node: Any, sans_font: str, mono_font: str) -> Any:
    """Adapt Aubergine structural defaults to a foreign ThemeSpec's fonts."""
    if isinstance(node, dict):
        return {k: _apply_brand_fonts(v, sans_font, mono_font) for k, v in node.items()}
    if node == "Ubuntu Mono":
        return mono_font
    if node == "Ubuntu":
        return sans_font
    return node


def _build_aubergine_pdf_defaults(spec: Any = None) -> dict[str, Any]:
    """Return structural Aubergine PDF theme defaults using dark/light ``dd:`` tokens."""
    defaults: dict[str, Any] = {
        "title_page": {
            "template": "default",
            "page_color": "dd:dark_aubergine",
            "top_line": False,
            "title_font": "Ubuntu",
            "title_size": r"\fontsize{36pt}{42pt}\selectfont",
            "title_color": "dd:#FFFFFF",
            "subtitle_font": "Ubuntu",
            "subtitle_size": r"\fontsize{16pt}{20pt}\selectfont",
            "subtitle_color": "dd:orange",
            "author_font": "Ubuntu",
            "author_size": r"\fontsize{13pt}{16pt}\selectfont",
            "author_color": "dd:#FFFFFF",
            "date_font": "Ubuntu",
            "date_size": r"\fontsize{11pt}{14pt}\selectfont",
            "date_color": "dd:warm_grey",
            "release_version_font": "Ubuntu Mono",
            "release_version_size": r"\fontsize{10pt}{13pt}\selectfont",
            "release_version_color": "dd:orange",
        },
        "headings": {
            "align": "alternate",
            "numbers_in_margin": True,
            "margin_space": "0.5em",
            "chapter": {
                "font": "Ubuntu",
                "size": r"\fontsize{24pt}{30pt}\selectfont",
                "color": "dd:primary",
                "number_margin": True,
                "number_line": True,
                "line_height": "6cm",
                "line_color": "dd:accent",
                "margin_space": "0.5em",
                "number_font": "Ubuntu",
                "number_size": r"\fontsize{28pt}{34pt}\selectfont",
                "number_color": "dd:primary",
            },
            "section": {
                "font": "Ubuntu",
                "size": r"\fontsize{17pt}{21pt}\selectfont",
                "color": "dd:secondary",
                "number_margin": True,
                "number_line": False,
                "number_font": "Ubuntu",
                "number_size": r"\fontsize{17pt}{21pt}\selectfont",
                "number_color": "dd:secondary",
            },
            "subsection": {
                "font": "Ubuntu",
                "size": r"\fontsize{13pt}{17pt}\selectfont",
                "color": "dd:primary",
                "number_margin": True,
                "number_line": False,
                "number_font": "Ubuntu",
                "number_size": r"\fontsize{13pt}{17pt}\selectfont",
                "number_color": "dd:primary",
            },
            "subsubsection": {
                "font": "Ubuntu",
                "size": r"\fontsize{11pt}{15pt}\selectfont",
                "color": "dd:text_muted",
                "number_margin": True,
                "number_line": False,
                "number_font": "Ubuntu",
                "number_size": r"\fontsize{11pt}{15pt}\selectfont",
                "number_color": "dd:text_muted",
            },
        },
        "parts": {
            "font": "Ubuntu",
            "size": r"\fontsize{42pt}{48pt}\selectfont",
            "color": "dd:primary",
            "number_font": "Ubuntu",
            "number_size": r"\fontsize{22pt}{26pt}\selectfont",
            "number_color": "dd:accent",
            "number_part_font": "Ubuntu",
            "number_part_size": r"\fontsize{18pt}{22pt}\selectfont",
            "number_part_color": "dd:text_muted",
            "number_number_font": "Ubuntu",
            "number_number_size": r"\fontsize{36pt}{42pt}\selectfont",
            "number_number_color": "dd:accent",
        },
        "epigraphs": {
            "width": r"0.55\textwidth",
            "format": r"— #1",
            "align_box": "right",
            "align_text": "left",
            "align_author": "right",
            "font": "Ubuntu",
            "size": r"\itshape\large",
            "color": "dd:text_muted",
            "author_font": "Ubuntu",
            "author_size": r"\small",
            "author_color": "dd:primary",
        },
        "draft": {
            "color": "#77295350",
            "font": "Ubuntu",
            "font_size": r"\Huge\bfseries\sffamily",
        },
        "admonitions": {
            "generic": {
                "style": "default",
                "title_icon": r"\faIcon{circle-info}",
                "title_icon_padding": "3ex",
                "title_decoration_spacing": "2mm",
                "title_background_color": "dd:primary",
                "title_icon_box_background_color": "dd:primary:darken:25",
                "title_font_color": "dd:primary:contrast:fg:page",
                "title_icon_color": "dd:this:title_icon_box_background_color:contrast:fg:page",
                "title_font_size": r"\large\bfseries",
                "title_font": "Ubuntu",
                "content_background_color": "dd:surface",
                "content_background_color_nested": "dd:surface_alt",
                "content_font_color": "dd:text",
                "content_font_size": r"\normalsize",
                "content_font": "",
                "before_skip": "2em plus 0.5em minus 0.5em",
                "after_skip": "1.5em plus 0.5em minus 0.5em",
            },
            "note": {
                "title_icon": r"\faIcon{bookmark}",
                "title_background_color": "dd:info",
                "title_icon_box_background_color": "dd:info:darken:20",
                "title_font_color": "dd:info:contrast:fg:page",
                "title_icon_color": "dd:this:title_icon_box_background_color:contrast:fg:page",
                "content_background_color": "dd:surface",
            },
            "tip": {
                "title_icon": r"\faIcon{lightbulb}",
                "title_background_color": "dd:success",
                "title_icon_box_background_color": "dd:success:darken:20",
                "title_font_color": "dd:success:contrast:fg:page",
                "title_icon_color": "dd:this:title_icon_box_background_color:contrast:fg:page",
                "content_background_color": "dd:surface",
            },
            "hint": {
                "title_icon": r"\faIcon{hand-point-right}",
                "title_background_color": "dd:success",
                "title_icon_box_background_color": "dd:success:darken:25",
                "title_font_color": "dd:success:contrast:fg:page",
                "title_icon_color": "dd:this:title_icon_box_background_color:contrast:fg:page",
                "content_background_color": "dd:surface",
            },
            "important": {
                "title_icon": r"\faIcon{exclamation}",
                "title_background_color": "dd:primary",
                "title_icon_box_background_color": "dd:primary:darken:20",
                "title_font_color": "dd:primary:contrast:fg:page",
                "title_icon_color": "dd:this:title_icon_box_background_color:contrast:fg:page",
                "content_background_color": "dd:surface_alt",
            },
            "warning": {
                "title_icon": r"\faIcon{triangle-exclamation}",
                "title_background_color": "dd:warning",
                "title_icon_box_background_color": "dd:warning:darken:20",
                "title_font_color": "dd:warning:contrast:fg:page",
                "title_icon_color": "dd:this:title_icon_box_background_color:contrast:fg:page",
                "content_background_color": "dd:surface",
            },
            "caution": {
                "title_icon": r"\faIcon{radiation}",
                "title_background_color": "dd:warning",
                "title_icon_box_background_color": "dd:warning:darken:25",
                "title_font_color": "dd:warning:contrast:fg:page",
                "title_icon_color": "dd:this:title_icon_box_background_color:contrast:fg:page",
                "content_background_color": "dd:surface",
            },
            "danger": {
                "title_icon": r"\faIcon{skull-crossbones}",
                "title_font": "Ubuntu",
                "title_background_color": "dd:danger",
                "title_icon_box_background_color": "dd:danger:darken:20",
                "title_font_color": "dd:danger:contrast:fg:page",
                "title_icon_color": "dd:this:title_icon_box_background_color:contrast:fg:page",
                "content_background_color": "dd:surface",
            },
            "error": {
                "title_icon": r"\faIcon{bug}",
                "title_background_color": "dd:danger",
                "title_icon_box_background_color": "dd:danger:darken:25",
                "title_font_color": "dd:danger:contrast:fg:page",
                "title_icon_color": "dd:this:title_icon_box_background_color:contrast:fg:page",
                "content_background_color": "dd:surface",
            },
            "attention": {
                "title_icon": r"\faIcon{bell}",
                "title_background_color": "dd:accent",
                "title_icon_box_background_color": "dd:accent:darken:20",
                "title_font_color": "dd:accent:contrast:fg:page",
                "title_icon_color": "dd:this:title_icon_box_background_color:contrast:fg:page",
                "content_background_color": "dd:surface",
            },
            "seealso": {
                "title_icon": r"\faIcon{arrow-up-right-from-square}",
                "title_background_color": "dd:secondary",
                "title_icon_box_background_color": "dd:secondary:darken:20",
                "title_font_color": "dd:secondary:contrast:fg:page",
                "title_icon_color": "dd:this:title_icon_box_background_color:contrast:fg:page",
                "content_background_color": "dd:surface",
            },
        },
        "tables": {
            "generic": {
                "style": "default",
                "title_style": "classic",
                "caption_position": "top",
                "caption_top_offset": "-0.5ex",
                "title_padding": "1.5ex",
                "title_text_offset": "0pt",
                "title_fade_dots": False,
                "title_background_fade_mask_color": "dd:page",
                "title_background_fade_shape": "rectangle",
                "header_background_color": "dd:primary",
                "header_font_color": "dd:primary:contrast:fg:page",
                "header_font": "Ubuntu",
                "header_font_size": r"\bfseries",
                "row_color_odd": "dd:surface",
                "row_color_even": "dd:page",
                "title_background_color": "dd:primary",
                "title_font_color": "dd:primary:contrast:fg:page",
                "title_font": "Ubuntu",
                "title_font_size": r"\bfseries",
            },
        },
        "figures": {
            "generic": {
                "style": "default",
                "caption_background_color": "dd:surface",
                "caption_font_color": "dd:primary",
                "caption_font": "Ubuntu",
                "caption_font_size": r"\small\sffamily\bfseries",
                "caption_padding": "1.5ex",
                "caption_align": "center",
            },
        },
        "code": {
            "generic": {
                "style": "default",
                "border_width": "0.8pt",
                "show_mac_dots": False,
                "language_label": "",
                "icon": r"\faIcon{code}",
                "icon_position": "after_mac_dots",
                "title_background_color": "dd:surface_alt",
                "title_font_color": "dd:accent",
                "title_font_size": r"\small\sffamily\bfseries",
                "title_font": "Ubuntu",
                "icon_color": "dd:accent",
                "icon_size": "",
                "content_background_color": "dd:surface",
                "content_font_color": "dd:text",
                "content_font_size": r"\normalsize",
                "content_font": "Ubuntu Mono",
                "border_color": "dd:primary",
            },
            "bash": {
                "show_mac_dots": True,
                "icon": r"\faIcon{terminal}",
                "title_background_color": "dd:surface_alt",
                "title_font_color": "dd:success",
                "icon_color": "dd:success",
                "border_color": "dd:border",
                "language_label": "Bash",
            },
            "sh": {
                "show_mac_dots": True,
                "icon": r"\faIcon{terminal}",
                "title_background_color": "dd:surface_alt",
                "title_font_color": "dd:success",
                "icon_color": "dd:success",
                "border_color": "dd:border",
            },
            "python": {
                "icon": r"\faIcon{python}",
                "title_background_color": "dd:secondary",
                "title_font_color": "dd:secondary:contrast:fg:page",
                "icon_color": "dd:secondary:contrast:fg:page",
                "border_color": "dd:secondary",
            },
        },
        "containers": {
            "default": {
                "style": "default",
                "title_style": "classic",
                "container_frame": True,
                "match_text_width": False,
                "title_icon": "",
                "title_font": "Ubuntu",
                "title_font_size": r"\large\bfseries",
                "title_color": "dd:primary",
                "title_font_color": "dd:primary:contrast:fg:page",
                "title_icon_color": "dd:primary:contrast:fg:page",
                "title_icon_font_size": "",
                "content_font": "",
                "content_font_size": r"\normalsize",
                "content_font_color": "dd:text",
                "content_background_color": "dd:surface",
                "before_skip": "2em plus 0.5em minus 0.5em",
                "after_skip": "1.5em plus 0.5em minus 0.5em",
            },
            "typewriter": {
                "style": "default",
                "title_style": "classic",
                "container_frame": False,
                "match_text_width": True,
                "title_icon": r"\faIcon{keyboard}",
                "title_font": "Ubuntu Mono",
                "title_font_size": r"\normalsize",
                "title_color": "dd:surface_alt",
                "title_font_color": "dd:text",
                "title_icon_color": "dd:accent",
                "title_icon_font_size": "",
                "content_font": "Ubuntu Mono",
                "content_font_size": r"\normalsize",
                "content_font_color": "dd:text",
                "content_background_color": "dd:page",
                "before_skip": "2em plus 0.5em minus 0.5em",
                "after_skip": "1.5em plus 0.5em minus 0.5em",
            },
            "highlight-section": {
                "style": "default",
                "title_style": "classic",
                "container_frame": False,
                "match_text_width": False,
                "title_icon": r"\faIcon{star}",
                "title_font": "Ubuntu",
                "title_font_size": r"\large\bfseries",
                "title_color": "dd:primary",
                "title_font_color": "dd:primary:contrast:fg:page",
                "title_icon_color": "dd:accent",
                "title_icon_font_size": "",
                "content_font": "",
                "content_font_size": r"\normalsize",
                "content_font_color": "dd:text",
                "content_background_color": "dd:surface_alt",
                "before_skip": "2em plus 0.5em minus 0.5em",
                "after_skip": "1.5em plus 0.5em minus 0.5em",
            },
            "alice": {
                "title": "Alice",
                "style": "participant",
                "title_style": "classic",
                "container_frame": True,
                "match_text_width": False,
                "title_icon": r"\faIcon{user}",
                "title_font": "Ubuntu",
                "title_font_size": r"\bfseries",
                "title_color": "dd:primary",
                "title_font_color": "dd:primary:contrast:fg:page",
                "title_icon_color": "dd:accent",
                "title_icon_font_size": "",
                "content_font": "",
                "content_font_size": r"\normalsize",
                "content_font_color": "dd:text",
                "content_background_color": "dd:surface",
                "before_skip": "2mm",
                "after_skip": "2mm",
                "frame_width": "0.2mm",
                "frame_arc": "0mm",
                "title_position": "left",
                "title_xshift": "1cm",
                "title_max_width": "-3cm",
            },
            "bob": {
                "title": "Bob",
                "style": "participant",
                "title_style": "classic",
                "container_frame": True,
                "match_text_width": False,
                "title_icon": r"\faIcon{user}",
                "title_font": "Ubuntu",
                "title_font_size": r"\bfseries",
                "title_color": "dd:secondary",
                "title_font_color": "dd:secondary:contrast:fg:page",
                "title_icon_color": "dd:accent",
                "title_icon_font_size": "",
                "content_font": "",
                "content_font_size": r"\normalsize",
                "content_font_color": "dd:text",
                "content_background_color": "dd:surface_alt",
                "before_skip": "2mm",
                "after_skip": "2mm",
                "frame_width": "0.2mm",
                "frame_arc": "0mm",
                "title_position": "right",
                "title_xshift": "-1cm",
                "title_max_width": "-3cm",
            },
            "folder": {
                "title": "Background Information",
                "style": "folder",
                "title_style": "classic",
                "container_frame": True,
                "match_text_width": False,
                "title_icon": "",
                "title_font": "Ubuntu",
                "title_font_size": r"\small\sffamily",
                "title_color": "dd:primary",
                "title_font_color": "dd:primary:contrast:fg:page",
                "title_background_color": "dd:secondary",
                "title_icon_color": "",
                "title_icon_font_size": "",
                "content_font": "",
                "content_font_size": r"\normalsize",
                "content_font_color": "dd:text",
                "content_background_color": "dd:surface",
                "border_width": "0.4pt",
                "show_shadow": True,
                "shadow_color": "dd:border",
                "before_skip": "2em plus 0.5em minus 0.5em",
                "after_skip": "1.5em plus 0.5em minus 0.5em",
            },
        },
        "needs": {
            "generic": {
                "style": "default",
                "segmentation_style": "solid",
                "title_vertical_position": "middle",
                "title_icon": r"\faIcon{clipboard-check}",
                "title_background_color": "dd:primary",
                "title_font_color": "dd:primary:contrast:fg:page",
                "title_color": "dd:primary:contrast:fg:page",
                "title_font_size": r"\large\bfseries",
                "title_font": "Ubuntu",
                "title_icon_color": "dd:primary:contrast:fg:page",
                "title_icon_size": "",
                "segmentation_color": "dd:primary",
                "metadata_background_color": "dd:surface",
                "metadata_key_color": "dd:primary",
                "metadata_key_font_size": r"\bfseries",
                "metadata_key_font": "Ubuntu",
                "metadata_font_color": "dd:text_muted",
                "metadata_font_size": r"\small",
                "metadata_font": "",
                "content_background_color": "dd:page",
                "content_font_color": "dd:text",
                "content_font_size": r"\normalsize",
                "content_font": "",
                "before_skip": "1.5em plus 0.5em minus 0.5em",
                "after_skip": "1.5em plus 0.5em minus 0.5em",
            },
            **{
                need_name: _aubergine_need_variant(tok)
                for need_name, tok in (
                    ("req", "secondary"),
                    ("spec", "info"),
                    ("decision", "success"),
                    ("risk", "danger"),
                )
            },
        },
        "sidebar": {
            "style": "default",
            "width": r"0.4\textwidth",
            "float_position": "R",
            "border_radius": "4pt",
            "border_width": "0.8pt",
            "border_color": "dd:primary",
            "title_icon": r"\faIcon{table-columns}",
            "title_font": "Ubuntu",
            "title_font_size": r"\large\bfseries",
            "title_background_color": "dd:primary",
            "title_font_color": "dd:primary:contrast:fg:page",
            "title_icon_color": "dd:accent",
            "subtitle_font": "Ubuntu",
            "subtitle_font_size": r"\small\itshape",
            "subtitle_font_color": "dd:secondary",
            "content_font": "",
            "content_font_size": r"\small",
            "content_font_color": "dd:text",
            "content_background_color": "dd:surface",
            "before_skip": "1.5em plus 0.5em minus 0.5em",
            "after_skip": "1.5em plus 0.5em minus 0.5em",
        },
        "highlights": {
            "style": "default",
            "title_text": "Highlights",
            "title_icon": "",
            "title_font": "Ubuntu",
            "title_font_size": r"\large\bfseries",
            "title_font_color": "dd:primary",
            "border_color": "dd:accent",
            "border_width": "3pt",
            "content_font": "",
            "content_font_size": r"\normalsize",
            "content_font_color": "dd:text",
            "content_background_color": "dd:surface",
            "before_skip": "1.5em plus 0.5em minus 0.5em",
            "after_skip": "1.5em plus 0.5em minus 0.5em",
        },
        "todo": {
            "style": "default",
            "title_icon": r"\faIcon{list-check}",
            "title_font": "Ubuntu",
            "title_font_size": r"\large\bfseries",
            "title_font_color": "dd:warning:contrast:fg:page",
            "title_background_color": "dd:warning",
            "content_font": "",
            "content_font_size": r"\normalsize",
            "content_font_color": "dd:text",
            "content_background_color": "dd:surface",
            "before_skip": "1.5em plus 0.5em minus 0.5em",
            "after_skip": "1.5em plus 0.5em minus 0.5em",
        },
        "topic": {
            "enabled": True,
            "style": "default",
            "title_icon": r"\faIcon{bookmark}",
            "title_font": "Ubuntu",
            "title_font_size": r"\large\bfseries",
            "title_font_color": "dd:primary:contrast:fg:page",
            "title_icon_color": "dd:accent",
            "title_background_color": "dd:primary",
            "border_color": "dd:border",
            "border_width": "0.8pt",
            "cutaway_depth": "12pt",
            "bottom_frame_color": "dd:primary",
            "bottom_frame_height": "3pt",
            "cutaway_fill_color": "dd:page",
            "content_font": "",
            "content_font_size": r"\normalsize",
            "content_font_color": "dd:text",
            "content_background_color": "dd:surface",
            "box_shadow": False,
            "before_skip": "1.5em plus 0.5em minus 0.5em",
            "after_skip": "1.5em plus 0.5em minus 0.5em",
        },
        "contents": {
            "enabled": True,
            "style": "default",
            "title_icon": r"\faIcon{list}",
            "title_font": "Ubuntu",
            "title_font_size": r"\large\bfseries",
            "title_font_color": "dd:primary:contrast:fg:page",
            "title_icon_color": "dd:accent",
            "title_background_color": "dd:primary",
            "border_color": "dd:border",
            "border_width": "0.8pt",
            "cutaway_depth": "12pt",
            "bottom_frame_color": "dd:primary",
            "bottom_frame_height": "3pt",
            "cutaway_fill_color": "dd:page",
            "content_font": "",
            "content_font_size": r"\normalsize",
            "content_font_color": "dd:text",
            "content_background_color": "dd:surface",
            "box_shadow": False,
            "before_skip": "1.5em plus 0.5em minus 0.5em",
            "after_skip": "1.5em plus 0.5em minus 0.5em",
        },
        "links": {
            "inner_color": "dd:secondary",
            "outer_color": "dd:accent",
        },
    }
    if spec is not None and getattr(spec, "name", None) != "aubergine":
        defaults["title_page"].update(
            {
                "page_color": "dd:primary:darken:35",
                "title_color": "dd:this:page_color:contrast:fg:page",
                "subtitle_color": "dd:accent",
                "author_color": "dd:this:page_color:contrast:fg:page",
                "date_color": "dd:this:page_color:contrast:fg:page",
                "release_version_color": "dd:accent",
            }
        )
        defaults["draft"]["color"] = "dd:border"
        fonts = getattr(spec, "fonts", None)
        sans = getattr(fonts, "sans_font", None) or AUBERGINE_THEME_SPEC.fonts.sans_font
        mono = getattr(fonts, "mono_font", None) or AUBERGINE_THEME_SPEC.fonts.mono_font
        defaults = _apply_brand_fonts(defaults, sans, mono)
        heading_fonts = getattr(fonts, "heading_fonts", {}) or {}
        for lvl in ("chapter", "section", "subsection", "subsubsection"):
            if heading_fonts.get(lvl) and lvl in defaults["headings"]:
                defaults["headings"][lvl]["font"] = heading_fonts[lvl]
                defaults["headings"][lvl]["number_font"] = heading_fonts[lvl]
        if heading_fonts.get("part"):
            for k in ("font", "number_font", "number_part_font", "number_number_font"):
                if k in defaults["parts"]:
                    defaults["parts"][k] = heading_fonts["part"]
    return defaults


def _on_config_inited_aubergine_pdf(app: Any, config: Any) -> None:
    """Apply Aubergine LaTeX structural styles without overriding user settings."""
    active = get_active_theme(config)

    pkg_dir = Path(__file__).parent.resolve()
    existing_paths = list(getattr(config, "doxtr_theme_style_paths", []) or [])
    style_path = str(pkg_dir / "latex_styles")
    if style_path not in existing_paths:
        config.doxtr_theme_style_paths = [style_path, *existing_paths]

    raw_cfg = getattr(config, "_raw_config", None) or {}
    if (
        (
            active.name == "aubergine"
            or (active.name == "core" and not has_explicit_brand_config(config))
        )
        and not raw_cfg.get("doxtr_main_font")
        and not getattr(config, "doxtr_main_font", None)
    ):
        config.doxtr_main_font = AUBERGINE_THEME_SPEC.fonts.main_font
        config.doxtr_main_font_options = AUBERGINE_THEME_SPEC.fonts.main_font_options
        config.doxtr_sans_font = AUBERGINE_THEME_SPEC.fonts.sans_font
        config.doxtr_mono_font = AUBERGINE_THEME_SPEC.fonts.mono_font
        config.doxtr_mono_font_options = AUBERGINE_THEME_SPEC.fonts.mono_font_options

    existing_defaults = dict(getattr(config, "doxtr_theme_defaults", {}) or {})
    merged = deep_update(_build_aubergine_pdf_defaults(active), existing_defaults)
    config.doxtr_theme_defaults = merged

    raw = raw_cfg
    if "doxtr_show_release" not in raw:
        config.doxtr_show_release = True
    if "doxtr_show_list_of_figures" not in raw:
        config.doxtr_show_list_of_figures = True
    if "doxtr_show_list_of_tables" not in raw:
        config.doxtr_show_list_of_tables = True
    if "doxtr_show_list_of_listings" not in raw:
        config.doxtr_show_list_of_listings = True
    if "doxtr_footer_logo_height" not in raw:
        config.doxtr_footer_logo_height = "1.5em"


def setup(app: Any) -> dict[str, Any]:
    """Register the Aubergine PDF renderer on top of ``doxtr-theme-aubergine`` & ``doxtr-pdf-theme-core``."""
    app.setup_extension("doxtr_theme_core")

    if (
        get_active_theme(app.config).name == "core"
        and not has_explicit_brand_config(app.config)
        and "doxtr_theme_aubergine" not in getattr(app, "extensions", {})
    ):
        activate_brand_theme(app, "aubergine")

    app.setup_extension("doxtr_pdf_theme_core")
    app.connect("config-inited", _on_config_inited_aubergine_pdf, priority=850)

    return {
        "version": __version__,
        "parallel_read_safe": True,
        "parallel_write_safe": True,
    }
