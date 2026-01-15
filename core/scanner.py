#!/usr/bin/env python3
"""
Scanner — escaneia arquivos Markdown e extrai headings.
Autor: Guilherme Crepaldi
"""

import re
import os
from config import HEADING_REGEX, EXTENSOES_MD


class Scanner:
    """Escaneia arquivos Markdown e extrai headings com niveis."""

    def __init__(self, min_level=1, max_level=6):
        self.min_level = min_level
        self.max_level = max_level
        self.heading_regex = re.compile(HEADING_REGEX, re.MULTILINE)

    def scan(self, path):
        """Escaneia arquivo ou diretorio e retorna lista de headings."""
        if os.path.isfile(path):
            return self._scan_arquivo(path)
        elif os.path.isdir(path):
            return self._scan_diretorio(path)
        raise ValueError(f"Path invalido: {path}")

    def _scan_diretorio(self, dir_path):
        """Escaneia todos os .md de um diretorio."""
        all_headings = []
        for root, dirs, files in os.walk(dir_path):
            dirs[:] = [d for d in dirs if not d.startswith(".")]
            for fname in sorted(files):
                ext = os.path.splitext(fname)[1].lower()
                if ext in EXTENSOES_MD:
                    fpath = os.path.join(root, fname)
                    headings = self._scan_arquivo(fpath)
                    all_headings.extend(headings)
        return all_headings

    def _scan_arquivo(self, fpath):
        """Extrai headings de um arquivo Markdown."""
        try:
            with open(fpath, "r", encoding="utf-8") as f:
                conteudo = f.read()
        except UnicodeDecodeError:
            try:
                with open(fpath, "r", encoding="latin-1") as f:
                    conteudo = f.read()
            except Exception:
                return []

        headings = []
        for match in self.heading_regex.finditer(conteudo):
            nivel = len(match.group(1))
            texto = match.group(2).strip()

            # Pula headings de nivel errado
            if nivel < self.min_level or nivel > self.max_level:
                continue

            # Pula linhas que sao na verdade codigo (dentro de ``` ```)
            # Isso eh uma heuristica simples
            if texto.startswith("```") or texto.startswith("~~~"):
                continue

            headings.append({
                "nivel": nivel,
                "texto": texto,
                "linha": conteudo[:match.start()].count("\n") + 1,
                "arquivo": os.path.basename(fpath) if os.path.isfile(fpath) else "",
            })

        return headings

    def scan_texto(self, texto):
        """Escaneia texto markdown diretamente."""
        headings = []
        for match in self.heading_regex.finditer(texto):
            nivel = len(match.group(1))
            texto_h = match.group(2).strip()
            if nivel < self.min_level or nivel > self.max_level:
                continue
            headings.append({
                "nivel": nivel,
                "texto": texto_h,
                "linha": texto[:match.start()].count("\n") + 1,
                "arquivo": "",
            })
        return headings
