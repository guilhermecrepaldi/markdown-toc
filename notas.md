Anotações pessoais — markdown-toc
==================================

Ideias:
- Suporte a TOC flutuante com CSS (position: sticky)
- Integracao com pre-commit hook pra auto-atualizar TOC em PRs
- Modo watch: monitora arquivo e regenera TOC automaticamente
- Extracao de TOC de sites (via URL)

Bugs conhecidos:
- Scanner nao detecta headings dentro de code blocks (``` ```)
- Anchor generation pode conflitar com anchors manuais
- Injector so funciona com marcador <!-- TOC --> — deveria ter fallback

Roadmap:
1. Suporte a heading com links: [texto](url)
2. Geracao de TOC para diretorios inteiros (com --recursive)
3. Plugin pra MkDocs, GitHub Pages

Notas:
- 2026-01-15: scanner, generator, anchors prontos. Formatos markdown e html.
- 2026-01-22: injector funcionando. Numberer com hierarquia correta.
