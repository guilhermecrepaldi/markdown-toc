#!/usr/bin/env python3
"""
Testes do markdown-toc.
Autor: Guilherme Crepaldi
"""

import sys
import os
import tempfile

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from core.scanner import Scanner
from core.generator import Generator
from core.anchors import gerar_anchor, gerar_anchor_unico
from core.numberer import Numberer
from core.injector import Injector


def test_scanner_extrai_headings():
    s = Scanner()
    texto = "# Titulo\n\nConteudo\n\n## Subtitulo\n\nMais conteudo\n\n### Sub-sub\n"
    headings = s.scan_texto(texto)
    assert len(headings) == 3
    assert headings[0]["texto"] == "Titulo"
    assert headings[1]["nivel"] == 2
    print("✓ test_scanner_extrai_headings")


def test_scanner_filtra_nivel():
    s = Scanner(min_level=2, max_level=3)
    texto = "# H1\n\n## H2\n\n### H3\n\n#### H4\n"
    headings = s.scan_texto(texto)
    assert len(headings) == 2
    assert headings[0]["texto"] == "H2"
    assert headings[1]["texto"] == "H3"
    print("✓ test_scanner_filtra_nivel")


def test_scanner_arquivo():
    with tempfile.NamedTemporaryFile(mode="w", suffix=".md", delete=False, encoding="utf-8") as f:
        f.write("# Teste\n\n## Sub\n\n### Detalhe\n")
        tmp = f.name
    headings = Scanner().scan(tmp)
    assert len(headings) == 3
    os.unlink(tmp)
    print("✓ test_scanner_arquivo")


def test_generator_markdown():
    g = Generator()
    headings = [
        {"nivel": 1, "texto": "Introducao"},
        {"nivel": 2, "texto": "Contexto"},
        {"nivel": 1, "texto": "Conclusao"},
    ]
    toc = g.gerar(headings)
    assert "[Introducao]" in toc
    assert "[Contexto]" in toc
    assert "[Conclusao]" in toc
    assert "(#introducao)" in toc
    print("✓ test_generator_markdown")


def test_generator_sem_anchor():
    g = Generator(gerar_anchor=False)
    headings = [{"nivel": 1, "texto": "Teste"}]
    toc = g.gerar(headings)
    assert "(" not in toc
    assert "- Teste" in toc
    print("✓ test_generator_sem_anchor")


def test_generator_html():
    g = Generator(formato="html")
    headings = [{"nivel": 1, "texto": "Inicio"}, {"nivel": 2, "texto": "Meio"}]
    toc = g.gerar(headings)
    assert "<nav" in toc
    assert "<a href=" in toc
    print("✓ test_generator_html")


def test_generator_json():
    g = Generator(formato="json")
    headings = [{"nivel": 1, "texto": "Topo"}, {"nivel": 2, "texto": "Sub"}]
    toc = g.gerar(headings)
    assert '"texto"' in toc
    assert '"anchor"' in toc
    print("✓ test_generator_json")


def test_generator_numbered():
    g = Generator(formato="numbered")
    headings = [
        {"nivel": 1, "texto": "Um"},
        {"nivel": 2, "texto": "Um ponto um"},
        {"nivel": 1, "texto": "Dois"},
    ]
    toc = g.gerar(headings)
    assert "1." in toc
    assert "1.1." in toc
    assert "2." in toc
    print("✓ test_generator_numbered")


def test_anchors():
    assert gerar_anchor("Hello World") == "hello-world"
    assert gerar_anchor("Ola Mundo!") == "ola-mundo"
    assert gerar_anchor("Python & JavaScript") == "python-and-javascript"
    assert gerar_anchor("  espacos  ") == "espacos"
    print("✓ test_anchors")


def test_anchor_unico():
    existentes = {"intro", "intro-1"}
    assert gerar_anchor_unico("intro", existentes) == "intro-2"
    assert gerar_anchor_unico("novo", existentes) == "novo"
    print("✓ test_anchor_unico")


def test_numberer():
    n = Numberer()
    assert n.proximo(0) == "1"
    assert n.proximo(1) == "1.1"
    assert n.proximo(1) == "1.2"
    assert n.proximo(0) == "2"
    assert n.proximo(0) == "3"
    assert n.proximo(2) == "3.0.1"
    print("✓ test_numberer")


def test_numberer_reset():
    n = Numberer()
    n.proximo(0)
    n.proximo(1)
    n.reset()
    assert n.proximo(0) == "1"
    print("✓ test_numberer_reset")


def test_injector():
    injector = Injector()
    conteudo = "# Titulo\n\n<!-- TOC -->\n\n## Sub\n"
    with tempfile.NamedTemporaryFile(mode="w", suffix=".md", delete=False, encoding="utf-8") as f:
        f.write(conteudo)
        tmp = f.name

    toc = "- [Titulo](#titulo)\n"
    result = injector.inject(tmp, toc)
    assert result == True

    with open(tmp, encoding="utf-8") as f:
        modified = f.read()
    assert "<!-- TOC -->" in modified
    assert "[Titulo](#titulo)" in modified
    os.unlink(tmp)
    print("✓ test_injector")


if __name__ == "__main__":
    test_scanner_extrai_headings()
    test_scanner_filtra_nivel()
    test_scanner_arquivo()
    test_generator_markdown()
    test_generator_sem_anchor()
    test_generator_html()
    test_generator_json()
    test_generator_numbered()
    test_anchors()
    test_anchor_unico()
    test_numberer()
    test_numberer_reset()
    test_injector()
    print("\n✅ Todos os testes passaram!")
