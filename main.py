#!/usr/bin/env python3
"""
markdown-toc — Gera TOC (Table of Contents) para arquivos Markdown.
CLI: md-toc --input README.md

Autor: Guilherme Crepaldi
"""

import sys
import os
import argparse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        description="md-toc — gerador de sumario/tabela de conteudos para Markdown"
    )
    parser.add_argument("--version", action="version", version="md-toc 0.2.0")

    parser.add_argument("--input", "-i", required=True, help="Arquivo ou diretorio Markdown")
    parser.add_argument("--output", "-o", help="Arquivo de saida (opcional, default: stdout)")
    parser.add_argument("--format", choices=["markdown", "html", "json", "numbered"],
                        default="markdown", help="Formato do sumario")
    parser.add_argument("--min-level", type=int, default=1, help="Nivel minimo de heading (1-6)")
    parser.add_argument("--max-level", type=int, default=6, help="Nivel maximo de heading (1-6)")
    parser.add_argument("--inject", action="store_true", help="Injeta TOC no proprio arquivo")
    parser.add_argument("--no-anchor", action="store_true", help="Nao gerar anchors")
    parser.add_argument("--bullet", default="-", help="Caractere da lista (-, *, +)")

    return parser.parse_args(argv)


def main():
    args = parse_args()

    from core.scanner import Scanner
    from core.generator import Generator
    from core.injector import Injector

    if not os.path.exists(args.input):
        print(f"Erro: arquivo nao encontrado: {args.input}", file=sys.stderr)
        sys.exit(1)

    # Escaneia headings
    scanner = Scanner(min_level=args.min_level, max_level=args.max_level)
    headings = scanner.scan(args.input)

    if not headings:
        print("Nenhum heading encontrado no arquivo.")
        return

    # Gera TOC
    generator = Generator(
        formato=args.format,
        gerar_anchor=not args.no_anchor,
        bullet=args.bullet,
    )
    toc = generator.gerar(headings)

    if args.inject:
        # Injeta TOC no proprio arquivo
        injector = Injector()
        modified = injector.inject(args.input, toc)
        if modified:
            print(f"✓ TOC injetada em: {args.input}")
        else:
            print("Nao foi possivel injetar TOC (marcador <!-- TOC --> nao encontrado)")
    elif args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(toc)
        print(f"✓ TOC salva em: {args.output}")
    else:
        print(toc)


if __name__ == "__main__":
    main()
