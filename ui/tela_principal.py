import tkinter as tk
from tkinter import messagebox, ttk

from models.arvore_huffman import ArvoreHuffman
from services.codificador import Codificador
from ui.animacoes import Animacoes
from ui.componentes import criar_botao, criar_titulo
from utils.constantes import (
    BG, PAINEL, PAINEL_SECUNDARIO, TEXTO, MUTED,
    ACCENT, BLUE, ORANGE, PURPLE
)


class TelaPrincipal:
    """Monta a interface e coordena os eventos da demonstração."""

    def __init__(self):
        self.janela = tk.Tk()
        self.janela.title("Huffman Lab | Visualizador interativo")
        self.janela.geometry("1280x820")
        self.janela.minsize(1050, 700)
        self.janela.configure(bg=BG)

        self.arvore = None
        self.codificador = None
        self.etapa_atual = 0
        self.texto = "BANANA"
        self.animacoes = Animacoes(self.janela, self._selecionar_etapa)

        self._montar_interface()
        self.entrada_var.set(self.texto)
        self.gerar_arvore()

    def executar(self):
        self.janela.mainloop()

    def _montar_interface(self):
        cabecalho = tk.Frame(self.janela, bg=BG)
        cabecalho.pack(fill="x", padx=24, pady=(18, 12))
        tk.Label(cabecalho, text="HUFFMAN LAB", bg=BG, fg=ACCENT,
                 font=("Segoe UI", 10, "bold")).pack(anchor="w")
        tk.Label(cabecalho, text="Árvore de Huffman", bg=BG, fg=TEXTO,
                 font=("Segoe UI", 25, "bold")).pack(anchor="w")
        tk.Label(cabecalho, text="Explore a construção, codificação e decodificação sem perda.",
                 bg=BG, fg=MUTED, font=("Segoe UI", 10)).pack(anchor="w")

        corpo = tk.Frame(self.janela, bg=BG)
        corpo.pack(fill="both", expand=True, padx=24, pady=(0, 18))

        self.lateral = tk.Frame(corpo, bg=PAINEL, width=320)
        self.lateral.pack(side="left", fill="y", padx=(0, 14))
        self.lateral.pack_propagate(False)
        criar_titulo(self.lateral, "ENTRADA").pack(anchor="w", padx=16, pady=(16, 8))

        self.entrada_var = tk.StringVar()
        tk.Entry(self.lateral, textvariable=self.entrada_var, bg=PAINEL_SECUNDARIO,
                 fg=TEXTO, insertbackground=TEXTO, relief="flat",
                 font=("Consolas", 11)).pack(fill="x", padx=16, ipady=10)
        criar_botao(self.lateral, "Gerar árvore", self.gerar_arvore, True).pack(
            fill="x", padx=16, pady=(9, 5))
        criar_botao(self.lateral, "Usar exemplo: BANANA", self.usar_exemplo).pack(
            fill="x", padx=16)

        tk.Frame(self.lateral, bg="#293650", height=1).pack(fill="x", padx=16, pady=16)
        criar_titulo(self.lateral, "CONSTRUÇÃO PASSO A PASSO").pack(anchor="w", padx=16)
        self.rotulo_etapa = tk.Label(self.lateral, text="Etapa 0", bg=PAINEL,
                                     fg=TEXTO, font=("Segoe UI", 16, "bold"))
        self.rotulo_etapa.pack(anchor="w", padx=16, pady=(8, 2))
        self.descricao_etapa = tk.Label(self.lateral, text="", bg=PAINEL, fg=MUTED,
                                         font=("Segoe UI", 9), justify="left",
                                         wraplength=280)
        self.descricao_etapa.pack(anchor="w", padx=16, pady=(0, 10))

        navegacao = tk.Frame(self.lateral, bg=PAINEL)
        navegacao.pack(fill="x", padx=16)
        criar_botao(navegacao, "← Anterior", self.etapa_anterior).pack(
            side="left", expand=True, fill="x", padx=(0, 5))
        criar_botao(navegacao, "Próxima →", self.proxima_etapa).pack(
            side="left", expand=True, fill="x")
        controles_animacao = tk.Frame(self.lateral, bg=PAINEL)
        controles_animacao.pack(fill="x", padx=16, pady=(7, 0))
        criar_botao(controles_animacao, "▶ Reproduzir", self.reproduzir).pack(
            side="left", expand=True, fill="x", padx=(0, 5))
        criar_botao(controles_animacao, "■ Parar", self.animacoes.parar).pack(
            side="left", expand=True, fill="x")

        self.progresso = ttk.Progressbar(self.lateral, mode="determinate", maximum=100)
        self.progresso.pack(fill="x", padx=16, pady=(12, 3))

        tk.Frame(self.lateral, bg="#293650", height=1).pack(fill="x", padx=16, pady=14)
        criar_titulo(self.lateral, "OPERAÇÕES").pack(anchor="w", padx=16)
        criar_botao(self.lateral, "Codificar texto", self.codificar).pack(
            fill="x", padx=16, pady=(9, 5))
        criar_botao(self.lateral, "Decodificar bits", self.decodificar).pack(
            fill="x", padx=16, pady=5)
        criar_botao(self.lateral, "Limpar resultado", self.limpar_resultado).pack(
            fill="x", padx=16, pady=5)

        principal = tk.Frame(corpo, bg=BG)
        principal.pack(side="left", fill="both", expand=True)
        painel_arvore = tk.Frame(principal, bg=PAINEL)
        painel_arvore.pack(fill="both", expand=True)
        topo = tk.Frame(painel_arvore, bg=PAINEL)
        topo.pack(fill="x", padx=16, pady=(13, 7))
        tk.Label(topo, text="VISUALIZAÇÃO DA ÁRVORE", bg=PAINEL, fg=TEXTO,
                 font=("Segoe UI", 11, "bold")).pack(side="left")
        self.status_arvore = tk.Label(topo, text="", bg=PAINEL, fg=MUTED,
                                      font=("Segoe UI", 8))
        self.status_arvore.pack(side="right")
        self.canvas = tk.Canvas(painel_arvore, bg="#0e1729", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True, padx=12, pady=(0, 12))
        self.canvas.bind("<Configure>", lambda _evento: self._desenhar_arvore())

        inferior = tk.Frame(principal, bg=BG)
        inferior.pack(fill="x", pady=(12, 0))
        self.painel_frequencias = tk.Frame(inferior, bg=PAINEL)
        self.painel_frequencias.pack(side="left", fill="both", expand=True, padx=(0, 7))
        self.painel_resultado = tk.Frame(inferior, bg=PAINEL)
        self.painel_resultado.pack(side="left", fill="both", expand=True, padx=(7, 0))
        criar_titulo(self.painel_frequencias, "TABELA DE CARACTERES E CÓDIGOS").pack(
            anchor="w", padx=14, pady=(12, 8))
        self.texto_frequencias = tk.Label(self.painel_frequencias, text="",
                                          bg=PAINEL, fg=MUTED, justify="left",
                                          anchor="w", font=("Consolas", 9))
        self.texto_frequencias.pack(fill="both", padx=14, pady=(0, 12))
        criar_titulo(self.painel_resultado, "RESULTADO DA CODIFICAÇÃO").pack(
            anchor="w", padx=14, pady=(12, 8))
        self.texto_resultado = tk.Label(self.painel_resultado, text="Codifique o texto para começar.",
                                        bg=PAINEL, fg=MUTED, justify="left",
                                        anchor="w", wraplength=390,
                                        font=("Segoe UI", 9))
        self.texto_resultado.pack(fill="both", padx=14, pady=(0, 12))

    def gerar_arvore(self):
        texto = self.entrada_var.get()
        if not texto:
            messagebox.showwarning("Entrada vazia", "Digite um texto para construir a árvore.")
            return
        try:
            self.animacoes.parar()
            self.texto = texto
            self.arvore = ArvoreHuffman(texto)
            self.codificador = Codificador(self.arvore)
            self.etapa_atual = 0
            self._atualizar_frequencias()
            self._selecionar_etapa(0)
            self.texto_resultado.config(text="Árvore pronta. Codifique o texto para ver o resultado.")
        except ValueError as erro:
            messagebox.showerror("Não foi possível construir", str(erro))

    def usar_exemplo(self):
        self.entrada_var.set("BANANA")
        self.gerar_arvore()

    def _atualizar_frequencias(self):
        linhas = ["CARACTERE   FREQ.   CÓDIGO", "─" * 31]
        frequencias = self.arvore.obter_frequencias()
        codigos = self.arvore.obter_codigos()
        for caractere, frequencia in sorted(
            frequencias.items(), key=lambda item: (-item[1], item[0])
        ):
            rotulo = "espaço" if caractere == " " else repr(caractere)
            linhas.append(f"{rotulo:<10}  {frequencia:<5}  {codigos[caractere]}")
        self.texto_frequencias.config(text="\n".join(linhas))

    def _selecionar_etapa(self, indice):
        if not self.arvore:
            return
        etapas = self.arvore.obter_etapas()
        self.etapa_atual = max(0, min(indice, len(etapas) - 1))
        total = len(etapas) - 1
        descricao = etapas[self.etapa_atual]["descricao"]
        if self.etapa_atual == 0:
            descricao += "\n\nCada folha representa um caractere e sua frequência."
        elif self.etapa_atual == total:
            descricao += "\n\nA raiz reúne todos os caracteres. A árvore está completa."
        else:
            descricao += "\n\nOs dois menores nós foram unidos. O pai recebe a soma."
        self.rotulo_etapa.config(text=f"Etapa {self.etapa_atual} de {total}")
        self.descricao_etapa.config(text=descricao)
        self.progresso["value"] = self.etapa_atual / max(total, 1) * 100
        self._desenhar_arvore()

    def etapa_anterior(self):
        self.animacoes.parar()
        self._selecionar_etapa(self.etapa_atual - 1)

    def proxima_etapa(self):
        self.animacoes.parar()
        self._selecionar_etapa(self.etapa_atual + 1)

    def reproduzir(self):
        etapas = self.arvore.obter_etapas()
        self.animacoes.iniciar(len(etapas), self.etapa_atual)

    def _desenhar_arvore(self):
        if not self.arvore or not hasattr(self, "canvas"):
            return
        canvas = self.canvas
        canvas.delete("all")
        largura = max(canvas.winfo_width(), 600)
        altura = max(canvas.winfo_height(), 300)
        componentes = self.arvore.obter_etapas()[self.etapa_atual]["componentes"]
        espacamento = largura / (len(componentes) + 1)

        for indice, no in enumerate(componentes):
            posicoes = {}
            contador = [0]
            self._calcular_posicoes(no, 0, posicoes, contador)
            folhas = max(contador[0], 1)
            profundidade = max((nivel for _, nivel in posicoes.values()), default=0)
            intervalo_y = min(82, max(120, altura - 75) / max(profundidade + 1, 1))
            intervalo_x = min(espacamento - 25, largura / (folhas + 1))
            inicio_x = espacamento * (indice + 1) - (folhas - 1) * intervalo_x / 2
            coordenadas = {
                chave: (inicio_x + x * intervalo_x, 48 + nivel * intervalo_y)
                for chave, (x, nivel) in posicoes.items()
            }
            self._desenhar_ligacoes(no, coordenadas)
            self._desenhar_nos(no, coordenadas)

        canvas.create_text(18, altura - 18, anchor="w",
                           text="0 = ramo esquerdo     1 = ramo direito",
                           fill=MUTED, font=("Segoe UI", 9))
        self.status_arvore.config(
            text=f"{len(componentes)} componente(s) · etapa {self.etapa_atual}/{len(self.arvore.etapas)-1}"
        )

    def _calcular_posicoes(self, no, nivel, posicoes, contador):
        if no.eh_folha:
            x = contador[0]
            contador[0] += 1
        else:
            esquerda = self._calcular_posicoes(no.esquerda, nivel + 1, posicoes, contador)
            direita = self._calcular_posicoes(no.direita, nivel + 1, posicoes, contador)
            x = (esquerda + direita) / 2
        posicoes[id(no)] = (x, nivel)
        return x

    def _desenhar_ligacoes(self, no, coordenadas):
        if no.eh_folha:
            return
        x, y = coordenadas[id(no)]
        for filho, bit, cor in (
            (no.esquerda, "0", ACCENT), (no.direita, "1", ORANGE)
        ):
            cx, cy = coordenadas[id(filho)]
            self.canvas.create_line(x, y + 23, cx, cy - 23, fill="#536987", width=2)
            self.canvas.create_text(
                (x + cx) / 2 + (-10 if bit == "0" else 10),
                (y + cy) / 2, text=bit, fill=cor,
                font=("Segoe UI", 9, "bold")
            )
            self._desenhar_ligacoes(filho, coordenadas)

    def _desenhar_nos(self, no, coordenadas):
        x, y = coordenadas[id(no)]
        raio = 23
        folha = no.eh_folha
        preenchimento = "#193c50" if folha else "#29345a"
        contorno = ACCENT if folha else PURPLE
        self.canvas.create_oval(
            x-raio, y-raio, x+raio, y+raio,
            fill=preenchimento, outline=contorno, width=2
        )
        rotulo = "␠" if no.caractere == " " else no.caractere if folha else str(no.frequencia)
        self.canvas.create_text(x, y-2, text=rotulo, fill=TEXTO,
                                font=("Segoe UI", 10, "bold"))
        self.canvas.create_text(x, y+34, text=f"freq. {no.frequencia}",
                                fill=MUTED, font=("Segoe UI", 8))
        if not folha:
            self._desenhar_nos(no.esquerda, coordenadas)
            self._desenhar_nos(no.direita, coordenadas)

    def codificar(self):
        if not self.codificador:
            return
        bits = self.codificador.codificar(self.texto)
        original, comprimido, economia = self.codificador.comparar_tamanhos(
            self.texto, bits
        )
        self.texto_resultado.config(
            text=f"TEXTO ORIGINAL\n{self.texto!r}\n\nSEQUÊNCIA DE BITS\n{bits}\n\n"
                 f"ANTES (UTF-8): {original} bits\n"
                 f"DEPOIS (HUFFMAN): {comprimido} bits\n"
                 f"ECONOMIA: {economia:.1f}%\n\n"
                 "A comparação considera os dados, sem cabeçalho ou árvore."
        )

    def decodificar(self):
        if not self.codificador:
            return
        bits = self.codificador.codificar(self.texto)
        recuperado = self.codificador.decodificar(bits)
        self.texto_resultado.config(
            text=f"BITS DECODIFICADOS\n{recuperado!r}\n\n"
                 f"Texto recuperado: {'sim' if recuperado == self.texto else 'não'}\n"
                 "0 percorre a esquerda; 1 percorre a direita."
        )

    def limpar_resultado(self):
        self.texto_resultado.config(
            text="Resultado limpo. A árvore e as frequências continuam disponíveis."
        )
