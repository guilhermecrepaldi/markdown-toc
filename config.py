#!/usr/bin/env python3
"""
Configuracoes do markdown-toc.
Autor: Guilherme Crepaldi
"""

import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Padrao de heading markdown
HEADING_REGEX = r"^(#{1,6})\s+(.+)$"

# Marcador de injecao de TOC
TOC_MARKER = "<!-- TOC -->"

# Extensoes de arquivo suportadas
EXTENSOES_MD = {".md", ".markdown", ".mdown", ".mkdn"}

# Caracteres especiais em anchors
ANCHOR_SPECIAL_CHARS = {
    " ": "-",
    ".": "",
    ",": "",
    ":": "",
    ";": "",
    "!": "",
    "?": "",
    "(": "",
    ")": "",
    "[": "",
    "]": "",
    "{": "",
    "}": "",
    "/": "-",
    "&": "and",
    "'": "",
    '"': "",
    "`": "",
    "*": "",
    "_": "",
    "#": "",
    "+": "",
    "=": "",
    "@": "",
    "$": "",
    "%": "",
    "^": "",
    "~": "",
    "|": "",
    "\\": "",
}
