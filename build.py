#!/usr/bin/env python3
"""Wrap chapter fragments in the site shell. Usage: python3 build.py"""

from pathlib import Path

ROOT = Path(__file__).parent
SRC = ROOT / "src"
OUT = ROOT / "chapters"

PARTS = [
    ("Part I — Fundamentals", [
        ("01", "why-triton", "What Triton Is, and Why Backends Exist"),
        ("02", "compilation-journey", "The Compilation Journey"),
        ("03", "mlir-crash-course", "Just Enough MLIR"),
        ("04", "tritongpu-dialect", "The TritonGPU Dialect and Layouts"),
        ("05", "backend-contract", "The Backend Contract"),
    ]),
    ("Part II — Things to Keep in Mind", [
        ("06", "nvidia-backend", "Inside the NVIDIA Backend"),
        ("07", "amd-backend", "Inside the AMD Backend"),
        ("08", "shared-infrastructure", "Shared Infrastructure You Should Reuse"),
        ("09", "runtime-driver", "The Runtime Side: Drivers and Launchers"),
        ("10", "upstream-churn", "Living with Upstream"),
    ]),
    ("Part III — Writing Your Plugin", [
        ("11", "ecosystem-tour", "A Tour of Real Third-Party Backends"),
        ("12", "scaffold", "Scaffolding Your Plugin, Step by Step"),
        ("13", "optimization-playbook", "The Optimization Playbook"),
        ("14", "best-practices", "Best Practices, Testing, and Shipping"),
    ]),
]

FLAT = [(no, slug, title) for _, chs in PARTS for no, slug, title in chs]

HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Writing a Third-Party Triton Backend</title>
<meta name="description" content="A course on building third-party Triton compiler backend plugins.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,400..800&family=Source+Serif+4:ital,opsz,wght@0,8..60,400..700;1,8..60,400..700&family=IBM+Plex+Mono:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{prefix}css/course.css">
</head>
<body>
<button class="menu-btn" aria-label="Toggle chapter list">☰ Chapters</button>
<div class="shell">
"""


def sidebar(current_slug, prefix):
    items = [f'<a class="brand" href="{prefix}index.html">'
             '<span class="trident">Ψ</span> Writing a Third-Party<br>Triton Backend'
             "<small>A course on the Triton plugin system</small></a>"]
    for part, chapters in PARTS:
        items.append(f'<div class="nav-part"><p class="nav-part-label">{part}</p><ol>')
        for no, slug, title in chapters:
            cur = ' class="current"' if slug == current_slug else ""
            items.append(f'<li><a{cur} href="{prefix}chapters/{no}-{slug}.html">'
                         f'<span class="chno">{no}</span>{title}</a></li>')
        items.append("</ol></div>")
    return '<nav class="sidebar" aria-label="Chapters">' + "".join(items) + "</nav>"


def pagenav(idx):
    parts = ['<nav class="pagenav">']
    if idx > 0:
        no, slug, title = FLAT[idx - 1]
        parts.append(f'<a class="prev" href="{no}-{slug}.html"><span class="dir">Previous</span>'
                     f'<span class="title">{no}. {title}</span></a>')
    if idx < len(FLAT) - 1:
        no, slug, title = FLAT[idx + 1]
        parts.append(f'<a class="next" href="{no}-{slug}.html"><span class="dir">Next</span>'
                     f'<span class="title">{no}. {title}</span></a>')
    parts.append("</nav>")
    return "".join(parts)


def build_chapter(idx):
    no, slug, title = FLAT[idx]
    src = SRC / f"{no}-{slug}.html"
    if not src.exists():
        print(f"skip (no source yet): {src.name}")
        return
    body = src.read_text()
    page = (HEAD.format(title=f"{no}. {title}", prefix="../")
            + sidebar(slug, "../")
            + '<div class="main"><main class="content">'
            + body
            + pagenav(idx)
            + '</main><aside class="toc"><p class="toc-label">On this page</p></aside></div>'
            + '</div><script src="../js/course.js"></script></body></html>')
    (OUT / f"{no}-{slug}.html").write_text(page)


def build_index():
    body = (SRC / "index.html").read_text()
    page = (HEAD.format(title="Home", prefix="")
            + sidebar(None, "")
            + '<div class="main"><main class="content">'
            + body
            + '</main><aside class="toc"><p class="toc-label">On this page</p></aside></div>'
            + '</div><script src="js/course.js"></script></body></html>')
    (ROOT / "index.html").write_text(page)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    build_index()
    for i in range(len(FLAT)):
        build_chapter(i)
    print(f"built index + {len(FLAT)} chapters")
