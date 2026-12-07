"""Operações de codificação, decodificação e comparação de tamanhos."""


class Codificador:
    """Codifica e decodifica textos usando uma árvore de Huffman pronta."""

    def __init__(self, arvore):
        self.arvore = arvore

    def codificar(self, texto):
        """Substitui cada caractere pelo código binário definido na árvore."""
        codigos = self.arvore.obter_codigos()
        try:
            return "".join(codigos[caractere] for caractere in texto)
        except KeyError as erro:
            raise ValueError(f"Caractere não presente na árvore: {erro.args[0]!r}")

    def decodificar(self, bits):
        """Lê os bits e percorre a árvore até encontrar cada folha."""
        if not bits:
            return ""

        raiz = self.arvore.raiz
        # Caso especial: árvore formada por uma única folha.
        if raiz.eh_folha:
            if any(bit != "0" for bit in bits):
                raise ValueError("Sequência inválida para esta árvore.")
            return raiz.caractere * len(bits)

        no_atual = raiz
        resultado = []

        for bit in bits:
            if bit not in ("0", "1"):
                raise ValueError("A sequência deve conter apenas 0 e 1.")

            # 0 segue para a esquerda; 1 segue para a direita.
            no_atual = no_atual.esquerda if bit == "0" else no_atual.direita
            if no_atual is None:
                raise ValueError("Sequência binária inválida.")

            # Ao chegar a uma folha, recupera o caractere e volta à raiz.
            if no_atual.eh_folha:
                resultado.append(no_atual.caractere)
                no_atual = raiz

        # Uma sequência válida precisa terminar exatamente na raiz.
        if no_atual is not raiz:
            raise ValueError("Sequência incompleta: terminou no meio de um caminho.")

        return "".join(resultado)

    def comparar_tamanhos(self, texto, bits_codificados):
        """Compara UTF-8 original com os bits gerados por Huffman.

        A comparação considera somente os dados, sem cabeçalho ou armazenamento
        da árvore. O tamanho original é calculado em bytes UTF-8 (8 bits/byte).
        """
        tamanho_original = len(texto.encode("utf-8")) * 8
        tamanho_huffman = len(bits_codificados)
        economia = (
            100 * (1 - tamanho_huffman / tamanho_original)
            if tamanho_original else 0
        )
        return tamanho_original, tamanho_huffman, economia
