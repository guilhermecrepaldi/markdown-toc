#!/usr/bin/env python3
"""
Anchors — gera anchors (identificadores) para headings Markdown.
Autor: Guilherme Crepaldi
"""

import re
from config import ANCHOR_SPECIAL_CHARS


def gerar_anchor(texto, prefixo="", sufixo=""):
    """
    Gera anchor URL-friendly a partir de texto de heading.

    Regras (compativel com GitHub):
    1. Lowercase
    2. Remove caracteres especiais
    3. Substitui espacos por hifens
    4. Remove hifens duplicados e nas pontas
    """
    if not texto:
        return ""

    anchor = texto.lower().strip()

    # Remove HTML tags
    anchor = re.sub(r"<[^>]+>", "", anchor)

    # Substitui caracteres especiais
    for char, replacement in ANCHOR_SPECIAL_CHARS.items():
        anchor = anchor.replace(char, replacement)

    # Remove tudo que nao for alfanumerico ou hifen
    anchor = re.sub(r"[^a-z0-9-]", "", anchor)

    # Remove hifens duplicados
    anchor = re.sub(r"-+", "-", anchor)

    # Remove hifens no inicio e fim
    anchor = anchor.strip("-")

    # Limita tamanho
    anchor = anchor[:80]

    return f"{prefixo}{anchor}{sufixo}"


def gerar_anchor_unico(anchor, existentes):
    """
    Garante anchor unico adicionando sufixo numerico se necessario.

    existentes: set de anchors ja usadas
    """
    if anchor not in existentes:
        return anchor

    count = 1
    while f"{anchor}-{count}" in existentes:
        count += 1
    return f"{anchor}-{count}"
