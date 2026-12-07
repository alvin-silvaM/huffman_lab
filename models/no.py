"""Nó utilizado para representar a árvore binária de Huffman."""


class No:
    """Representa uma folha (caractere) ou um nó interno (junção de nós)."""

    def __init__(self, frequencia, caractere=None, esquerda=None, direita=None):
        # Frequência do caractere ou soma das frequências dos descendentes.
        self.frequencia = frequencia
        # Folhas possuem caractere; nós internos deixam este atributo como None.
        self.caractere = caractere
        # Referências para os filhos esquerdo (bit 0) e direito (bit 1).
        self.esquerda = esquerda
        self.direita = direita

    @property
    def eh_folha(self):
        """Indica se o nó representa um caractere, ou seja, se não é interno."""
        return self.caractere is not None

    def __repr__(self):
        """Representação curta, útil ao inspecionar nós durante testes."""
        if self.eh_folha:
            return f"No({self.caractere!r}, {self.frequencia})"
        return f"No(interno, {self.frequencia})"
