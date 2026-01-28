#!/usr/bin/env python3
"""
Numberer — gerencia numeracao hierarquica de TOC (1, 1.1, 1.1.1, etc).
Autor: Guilherme Crepaldi
"""


class Numberer:
    """
    Gerencia numeracao hierarquica.

    Uso:
        n = Numberer()
        n.proximo(0)  # -> 1
        n.proximo(1)  # -> 1.1
        n.proximo(1)  # -> 1.2
        n.proximo(0)  # -> 2
    """

    def __init__(self):
        self.contadores = {}  # nivel -> contador

    def proximo(self, nivel):
        """
        Retorna o proximo numero no nivel especificado.
        Niveis mais altos resetam os sub-niveis.
        """
        # Reseta contadores de niveis mais profundos
        niveis_resetar = [k for k in self.contadores if k > nivel]
        for k in niveis_resetar:
            del self.contadores[k]

        # Incrementa este nivel
        self.contadores[nivel] = self.contadores.get(nivel, 0) + 1

        # Se nao estamos no nivel base, garante que niveis intermediarios existam
        for i in range(nivel):
            if i not in self.contadores:
                self.contadores[i] = 0  # nivel intermediario nao iniciado

        # Constroi string de numeracao
        partes = []
        for i in range(nivel + 1):
            if i in self.contadores:
                partes.append(str(self.contadores[i]))

        return ".".join(partes)

    def reset(self):
        """Reseta todos os contadores."""
        self.contadores = {}
