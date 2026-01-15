#!/usr/bin/env python3
"""
Generator — gera TOC em diferentes formatos a partir de headings.
Autor: Guilherme Crepaldi
"""

from core.anchors import gerar_anchor
from core.numberer import Numberer


class Generator:
    """Gera Table of Contents em markdown, html, json ou numerado."""

    def __init__(self, formato="markdown", gerar_anchor=True, bullet="-"):
        self.formato = formato
        self.gerar_anchor = gerar_anchor
        self.bullet = bullet
        self.numberer = Numberer()

    def gerar(self, headings):
        """Gera TOC no formato especificado."""
        if self.formato == "markdown":
            return self._gerar_markdown(headings)
        elif self.formato == "html":
            return self._gerar_html(headings)
        elif self.formato == "json":
            return self._gerar_json(headings)
        elif self.formato == "numbered":
            return self._gerar_numbered(headings)
        raise ValueError(f"Formato desconhecido: {self.formato}")

    def _gerar_markdown(self, headings):
        """Gera TOC em formato Markdown (lista aninhada)."""
        if not headings:
            return ""

        linhas = ["## Sumario\n"]
        nivel_base = min(h["nivel"] for h in headings)
        context = 0  # ultimo nivel inserido

        for h in headings:
            indent = "  " * (h["nivel"] - nivel_base)
            texto = h["texto"]

            if self.gerar_anchor:
                anchor = gerar_anchor(texto)
                item = f'{indent}{self.bullet} [{texto}](#{anchor})'
            else:
                item = f'{indent}{self.bullet} {texto}'

            linhas.append(item)

        return "\n".join(linhas) + "\n"

    def _gerar_html(self, headings):
        """Gera TOC como HTML <ul>/<li> aninhado."""
        if not headings:
            return ""

        linhas = ['<nav class="toc">', '<h2>Sumario</h2>', "<ul>"]
        nivel_base = min(h["nivel"] for h in headings)
        stack = [nivel_base]

        for h in headings:
            nivel = h["nivel"]
            texto = h["texto"]

            # Fecha listas anteriores se necessario
            while stack and stack[-1] > nivel:
                linhas.append("  " * len(stack) + "</ul>")
                stack.pop()
                linhas.append("  " * len(stack) + "</li>")

            # Abre nova lista se aprofundou
            if not stack or stack[-1] < nivel:
                linhas.append("  " * len(stack) + "<ul>")
                stack.append(nivel)

            # Fecha item anterior se mesmo nivel
            if stack and stack[-1] == nivel and len(linhas) > 2:
                linhas.append("  " * (len(stack) - 1) + "</li>")

            anchor = gerar_anchor(texto) if self.gerar_anchor else ""
            if anchor:
                linhas.append("  " * len(stack) + f'<li><a href="#{anchor}">{texto}</a>')
            else:
                linhas.append("  " * len(stack) + f"<li>{texto}")

        # Fecha todos os niveis restantes
        while stack:
            linhas.append("  " * len(stack) + "</li>")
            linhas.append("  " * len(stack) + "</ul>")
            stack.pop()

        linhas.append("</nav>")
        return "\n".join(linhas) + "\n"

    def _gerar_json(self, headings):
        """Gera TOC como JSON estruturado."""
        import json
        arvore = self._build_tree(headings)
        return json.dumps(arvore, ensure_ascii=False, indent=2)

    def _build_tree(self, headings):
        """Constroi arvore hierarquica de headings."""
        if not headings:
            return []

        raiz = []
        stack = [{"nivel": 0, "children": raiz}]

        for h in headings:
            node = {
                "nivel": h["nivel"],
                "texto": h["texto"],
                "anchor": gerar_anchor(h["texto"]) if self.gerar_anchor else "",
                "children": [],
            }

            # Sobe na pilha ate achar o pai certo
            while stack and stack[-1]["nivel"] >= h["nivel"]:
                stack.pop()

            if stack:
                stack[-1]["children"].append(node)
            else:
                raiz.append(node)

            stack.append(node)

        return raiz

    def _gerar_numbered(self, headings):
        """Gera TOC numerado (1. 2. 3. com subnumeracao)."""
        if not headings:
            return ""

        linhas = ["## Sumario\n"]
        nivel_base = min(h["nivel"] for h in headings)

        for h in headings:
            relativo = h["nivel"] - nivel_base
            indent = "  " * relativo
            numero = self.numberer.proximo(relativo)
            texto = h["texto"]

            if self.gerar_anchor:
                anchor = gerar_anchor(texto)
                linhas.append(f'{indent}{numero}. [{texto}](#{anchor})')
            else:
                linhas.append(f'{indent}{numero}. {texto}')

        return "\n".join(linhas) + "\n"
