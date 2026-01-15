#!/usr/bin/env python3
"""
Injector — injeta TOC em arquivos Markdown usando marcador.
Autor: Guilherme Crepaldi
"""

from config import TOC_MARKER


class Injector:
    """Injeta TOC em arquivos Markdown usando <!-- TOC --> marker."""

    def inject(self, fpath, toc_content):
        """
        Injeta conteudo TOC no arquivo substituindo o marcador.

        Retorna True se modificou, False se nao encontrou marcador.
        """
        try:
            with open(fpath, "r", encoding="utf-8") as f:
                conteudo = f.read()
        except Exception as e:
            print(f"Erro lendo {fpath}: {e}")
            return False

        if TOC_MARKER not in conteudo:
            return False

        novo_conteudo = conteudo.replace(TOC_MARKER, TOC_MARKER + "\n" + toc_content, 1)

        with open(fpath, "w", encoding="utf-8") as f:
            f.write(novo_conteudo)

        return True

    def remove(self, fpath):
        """
        Remove TOC injetada (remove conteudo entre <!-- TOC --> e <!-- ENDTOC -->).
        Retorna True se modificou.
        """
        try:
            with open(fpath, "r", encoding="utf-8") as f:
                conteudo = f.read()
        except Exception:
            return False

        start_marker = "<!-- TOC -->"
        end_marker = "<!-- ENDTOC -->"

        if start_marker not in conteudo:
            return False

        if end_marker not in conteudo:
            # Remove apenas o marcador se nao tiver end marker
            novo = conteudo.replace(start_marker, start_marker + "\n<!-- TOC removida -->")
        else:
            start_idx = conteudo.index(start_marker) + len(start_marker)
            end_idx = conteudo.index(end_marker)
            novo = conteudo[:start_idx] + "\n" + conteudo[end_idx:]

        with open(fpath, "w", encoding="utf-8") as f:
            f.write(novo)

        return True
