"""Tests for doxtr-pdf-theme-aubergine light & dark LaTeX/PDF generation."""

from __future__ import annotations

import importlib.util
import re
import shutil
import subprocess
import sys
from pathlib import Path

from sphinx.application import Sphinx

from doxtr_theme_core import get_contrast_ratio


def _extract_tex_rgb_colors(tex: str) -> dict[str, str]:
    """Extract all \\definecolor{name}{rgb}{r, g, b} and Sphinx link colors as #RRGGBB."""
    colors: dict[str, str] = {}
    for name, r, g, b in re.findall(
        r"\\definecolor\{([^}]+)\}\{rgb\}\{\s*([0-9.]+)\s*,\s*([0-9.]+)\s*,\s*([0-9.]+)\s*\}",
        tex,
    ):
        colors[name] = "#{:02X}{:02X}{:02X}".format(
            int(round(float(r) * 255)),
            int(round(float(g) * 255)),
            int(round(float(b) * 255)),
        )
    for link_key in ("InnerLinkColor", "OuterLinkColor"):
        m = re.search(
            rf"{link_key}=\{{rgb\}}\{{\s*([0-9.]+)\s*,\s*([0-9.]+)\s*,\s*([0-9.]+)\s*\}}",
            tex,
        )
        if m:
            colors[link_key] = "#{:02X}{:02X}{:02X}".format(
                *(int(round(float(x) * 255)) for x in m.groups())
            )
    return colors


def _assert_aubergine_tex_wcag(tex: str, mode: str, min_ratio: float = 4.5) -> None:
    """Assert all emitted Aubergine text/icon pairs meet WCAG contrast."""
    c = _extract_tex_rgb_colors(tex)
    page_bg = c["ddpagebackground"]
    title_bg = c["titlepagecolor"]
    body_fg = c["ddbodytextcolor"]

    pairs: list[tuple[str, str]] = [
        ("ddbodytextcolor", page_bg),
        ("InnerLinkColor", page_bg),
        ("OuterLinkColor", page_bg),
        ("ddtitlecolor", title_bg),
        ("ddsubtitlecolor", title_bg),
        ("ddauthorcolor", title_bg),
        ("dddatecolor", title_bg),
        ("ddreleaseversioncolor", title_bg),
        ("ddpartcolor", page_bg),
        ("ddpartnumbercolor", page_bg),
        ("ddpartnumberpartcolor", page_bg),
        ("ddpartnumbernumbercolor", page_bg),
        ("ddchaptercolor", page_bg),
        ("ddchapternumbercolor", page_bg),
        ("ddsectioncolor", page_bg),
        ("ddsectionnumbercolor", page_bg),
        ("ddsubsectioncolor", page_bg),
        ("ddsubsectionnumbercolor", page_bg),
        ("ddsubsubsectioncolor", page_bg),
        ("ddsubsubsectionnumbercolor", page_bg),
        ("ddepigraphcolor", page_bg),
        ("ddepigraphauthorcolor", page_bg),
        ("ddtableheaderfg", "ddtableheaderbg"),
        ("ddconttitletextfgtable", "ddconttitlefgtable"),
        (body_fg, "sphinxTableRowColorOdd"),
        (body_fg, "sphinxTableRowColorEven"),
        ("ddfigcaptionfg", "ddfigcaptionbg"),
        ("ddconttitletextfgdefault", "ddconttitlefgdefault"),
        ("ddconticonfgdefault", "ddconttitlefgdefault"),
        ("ddcontcontentfgdefault", "ddcontcontentbgdefault"),
        ("ddparttitletextfgalice", "ddparttitlefgalice"),
        ("ddparticonfgalice", "ddparttitlefgalice"),
        ("ddpartcontentfgalice", "ddpartcontentbgalice"),
        ("ddparttitletextfgbob", "ddparttitlefgbob"),
        ("ddparticonfgbob", "ddparttitlefgbob"),
        ("ddpartcontentfgbob", "ddpartcontentbgbob"),
        ("ddfoldertfgfolder", "ddfoldertbgfolder"),
        ("ddfoldercfgfolder", "ddfoldercbgfolder"),
        ("ddsidebartitlefg", "ddsidebartitlebg"),
        ("ddsidebariconfg", "ddsidebartitlebg"),
        ("ddsidebarsubtitlefg", "ddsidebarcontentbg"),
        ("ddsidebarcontentfg", "ddsidebarcontentbg"),
        ("ddhighlightstitlefg", "ddhighlightscontentbg"),
        ("ddhighlightscontentfg", "ddhighlightscontentbg"),
        ("ddtodotitlefg", "ddtodotitlebg"),
        ("ddtodocontentfg", "ddtodocontentbg"),
        ("ddtopictitlefg", "ddtopictitlebg"),
        ("ddtopiccontentfg", "ddtopiccontentbg"),
        ("ddcontentstitlefg", "ddcontentstitlebg"),
        ("ddcontentscontentfg", "ddcontentscontentbg"),
    ]

    for adm in (
        "generic", "note", "tip", "hint", "important",
        "warning", "caution", "danger", "error", "attention", "seealso",
    ):
        if f"ddadmon@{adm}@titlebg" in c:
            pairs.extend([
                (f"ddadmon@{adm}@titlefg", f"ddadmon@{adm}@titlebg"),
                (f"ddadmon@{adm}@iconfg", f"ddadmon@{adm}@iconboxbg"),
                (f"ddadmon@{adm}@contentfg", f"ddadmon@{adm}@contentbg"),
                (f"ddadmon@{adm}@contentfg", f"ddadmon@{adm}@contentbgnested"),
            ])

    for need in ("generic", "req", "spec", "decision", "risk"):
        if f"ddneed@{need}@titlebg" in c:
            pairs.extend([
                (f"ddneed@{need}@titlefg", f"ddneed@{need}@titlebg"),
                (f"ddneed@{need}@iconfg", f"ddneed@{need}@titlebg"),
                (f"ddneed@{need}@metafg", f"ddneed@{need}@metabg"),
                (f"ddneed@{need}@metakeyfg", f"ddneed@{need}@metabg"),
                (f"ddneed@{need}@contentfg", f"ddneed@{need}@contentbg"),
            ])

    if importlib.util.find_spec("sphinx_needs") is not None:
        assert "ddneed@decision@metakeyfg" in c

    for code_lang in ("generic", "bash", "sh", "python"):
        if f"ddcodetitlebg_{code_lang}" in c:
            pairs.extend([
                (f"ddcodetitlefg_{code_lang}", f"ddcodetitlebg_{code_lang}"),
                (f"ddcodeicon_{code_lang}", f"ddcodetitlebg_{code_lang}"),
                (f"ddcodefg_{code_lang}", f"ddcodebg_{code_lang}"),
            ])

    for fg_ref, bg_ref in pairs:
        fg_hex = fg_ref if fg_ref.startswith("#") else c[fg_ref]
        bg_hex = bg_ref if bg_ref.startswith("#") else c[bg_ref]
        ratio = get_contrast_ratio(fg_hex, bg_hex)
        assert ratio >= min_ratio, f"[{mode}] {fg_ref} ({fg_hex}) on {bg_ref} ({bg_hex}) = {ratio:.2f}:1 < {min_ratio}"

    # Specifically ensure title and author on the dark cover stay crisp high-contrast white
    assert get_contrast_ratio(c["ddtitlecolor"], title_bg) >= 15.0, (
        f"[{mode}] ddtitlecolor {c['ddtitlecolor']} on {title_bg}"
    )
    assert get_contrast_ratio(c["ddauthorcolor"], title_bg) >= 15.0, (
        f"[{mode}] ddauthorcolor {c['ddauthorcolor']} on {title_bg}"
    )


def test_pdf_theme_aubergine_light_and_dark_latex_output(tmp_path: Path) -> None:
    _exts = ["doxtr_theme_aubergine"]
    if importlib.util.find_spec("sphinx_needs") is not None:
        _exts.append("sphinx_needs")
    src = tmp_path / "src"
    src.mkdir()
    (src / "conf.py").write_text(
        f"""
project = "Aubergine PDF Test"
author = "Doxtr"
extensions = {_exts!r}
doxtr_pdf_renderer = "doxtr_pdf_theme_aubergine"
latex_documents = [("index", "aub.tex", "Aubergine PDF Test", "Doxtr", "manual")]
""",
        encoding="utf-8",
    )
    (src / "index.rst").write_text(
        """
Aubergine Document
==================

.. note::

   Light and dark readable note body.

.. code-block:: python

   def color() -> str:
       return "aubergine"
""",
        encoding="utf-8",
    )

    out_light = tmp_path / "out_light"
    app_l = Sphinx(
        str(src),
        str(src),
        str(out_light),
        str(tmp_path / "dt_l"),
        buildername="latex",
        confoverrides={"doxtr_color_scheme": "light"},
        status=None,
        warning=None,
    )
    app_l.build(force_all=True)

    out_dark = tmp_path / "out_dark"
    app_d = Sphinx(
        str(src),
        str(src),
        str(out_dark),
        str(tmp_path / "dt_d"),
        buildername="latex",
        confoverrides={"doxtr_color_scheme": "dark"},
        status=None,
        warning=None,
    )
    app_d.build(force_all=True)

    assert "doxtr_pdf_theme_aubergine" in app_l.extensions
    assert "doxtr_pdf_theme_aubergine" in app_d.extensions
    assert app_l.config.doxtr_dark_mode is False
    assert app_d.config.doxtr_dark_mode is True
    assert app_l.config.doxtr_resolved_semantic_palette["primary"] == "#5B21B6"
    assert app_d.config.doxtr_resolved_semantic_palette["dark"]["page"] == "#111015"
    assert app_l.config.doxtr_main_font == "Ubuntu"

    tex_l = (out_light / "aub.tex").read_text(encoding="utf-8")
    tex_d = (out_dark / "aub.tex").read_text(encoding="utf-8")
    assert "Aubergine" in tex_l and "Aubergine" in tex_d
    # Dark build sets distinct dark page background color in LaTeX preamble
    assert r"\pagecolor{ddpagebackground}" in tex_d
    assert r"\definecolor{ddpagebackground}" in tex_l
    assert r"\definecolor{ddpagebackground}" in tex_d
    bg_l = [line for line in tex_l.splitlines() if "ddpagebackground" in line and "definecolor" in line][0]
    bg_d = [line for line in tex_d.splitlines() if "ddpagebackground" in line and "definecolor" in line][0]
    assert bg_l != bg_d
    assert tex_l != tex_d

    _assert_aubergine_tex_wcag(tex_l, "light")
    _assert_aubergine_tex_wcag(tex_d, "dark")

    for sty_path, code_bg in (
        (out_light / "sphinxhighlight.sty", "#FAF8FC"),
        (out_dark / "sphinxhighlight.sty", "#1A1721"),
    ):
        sty_text = sty_path.read_text(encoding="utf-8")
        for line in re.findall(r"PYG@tok@[^\n]+", sty_text):
            fbox_m = re.search(r"\\fcolorbox\[rgb\]\{[^}]+\}\{([0-9.]+),([0-9.]+),([0-9.]+)\}", line)
            cbox_m = None if fbox_m else re.search(r"\\colorbox\[rgb\]\{([0-9.]+),([0-9.]+),([0-9.]+)\}", line)
            m_bg = fbox_m or cbox_m
            bg = (
                "#{:02X}{:02X}{:02X}".format(*(int(round(float(x) * 255)) for x in m_bg.groups()))
                if m_bg
                else code_bg
            )
            for tc in re.finditer(r"\\textcolor\[rgb\]\{([0-9.]+),([0-9.]+),([0-9.]+)\}", line):
                fg = "#{:02X}{:02X}{:02X}".format(*(int(round(float(x) * 255)) for x in tc.groups()))
                assert get_contrast_ratio(fg, bg) >= 4.5, f"{sty_path.name}: {line} -> {fg} on {bg}"

    if shutil.which("lualatex") and shutil.which("latexmk"):
        subprocess.run(
            ["make", "-C", str(out_light), "all-pdf"],
            check=True,
            capture_output=True,
            text=True,
        )
        subprocess.run(
            ["make", "-C", str(out_dark), "all-pdf"],
            check=True,
            capture_output=True,
            text=True,
        )
        assert (out_light / "aub.pdf").stat().st_size > 1000
        assert (out_dark / "aub.pdf").stat().st_size > 1000
