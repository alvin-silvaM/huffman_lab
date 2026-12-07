"""Construção e consulta da árvore de Huffman."""

import heapq

from models.no import No


class ArvoreHuffman:
    """Constrói a árvore combinando repetidamente os dois menores nós."""

    def __init__(self, texto):
        # A árvore precisa de pelo menos um caractere para ser construída.
        if not texto:
            raise ValueError("O texto não pode estar vazio.")

        self.texto = texto
        self.frequencias = self._contar_frequencias(texto)
        self.raiz = None
        self.etapas = []
        self.codigos = {}
        self._construir()

    @staticmethod
    def _contar_frequencias(texto):
        """Conta quantas vezes cada caractere aparece."""
        frequencias = {}
        for caractere in texto:
            if caractere not in frequencias:
                frequencias[caractere] = 0
            frequencias[caractere] += 1
        return frequencias

    @staticmethod
    def _rotulo(no):
        """Gera um nome curto para descrever um nó durante a demonstração."""
        return repr(no.caractere) if no.eh_folha else "nó interno"

    def _construir(self):
        """Monta a árvore usando uma fila de prioridade (heap mínimo)."""
        fila = []
        ordem = 0  # Desempata frequências iguais sem comparar objetos No.

        # Cada caractere começa em uma folha. A heap mantém os menores na frente.
        for caractere, frequencia in sorted(
            self.frequencias.items(), key=lambda item: (item[1], item[0])
        ):
            no = No(frequencia, caractere=caractere)
            heapq.heappush(fila, (frequencia, ordem, no))
            ordem += 1

        # Guarda o estado inicial para que a interface possa exibi-lo.
        self.etapas.append({
            "descricao": "Frequências iniciais",
            "componentes": [item[2] for item in sorted(fila)],
        })

        # Une sempre os dois componentes de menor frequência.
        while len(fila) > 1:
            freq_esq, _, esquerda = heapq.heappop(fila)
            freq_dir, _, direita = heapq.heappop(fila)

            # O novo nó interno guarda a soma e aponta para os dois filhos.
            pai = No(freq_esq + freq_dir, esquerda=esquerda, direita=direita)
            heapq.heappush(fila, (pai.frequencia, ordem, pai))
            ordem += 1

            # Registra uma cópia do estado da fila após cada combinação.
            self.etapas.append({
                "descricao": (
                    f"Combinar {self._rotulo(esquerda)} ({freq_esq}) + "
                    f"{self._rotulo(direita)} ({freq_dir}) = {pai.frequencia}"
                ),
                "componentes": [item[2] for item in sorted(fila)],
            })

        # O único elemento restante é a raiz da árvore completa.
        self.raiz = fila[0][2]
        self._gerar_codigos(self.raiz, "")

    def _gerar_codigos(self, no, prefixo):
        """Percorre a árvore: esquerda acrescenta 0 e direita acrescenta 1."""
        if no.eh_folha:
            # Árvore com um único caractere: usa 0 para evitar código vazio.
            self.codigos[no.caractere] = prefixo or "0"
            return

        self._gerar_codigos(no.esquerda, prefixo + "0")
        self._gerar_codigos(no.direita, prefixo + "1")

    def obter_codigos(self):
        """Retorna os códigos sem permitir alteração do dicionário interno."""
        return self.codigos.copy()

    def obter_frequencias(self):
        """Retorna uma cópia das frequências dos caracteres."""
        return self.frequencias.copy()

    def obter_etapas(self):
        """Retorna a sequência de estados usada pela animação da interface."""
        return self.etapas[:]

