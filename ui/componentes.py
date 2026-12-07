import tkinter as tk
from utils.constantes import TEXTO, ACCENT, PAINEL_SECUNDARIO


def criar_titulo(parent, texto, cor=ACCENT):
    return tk.Label(
        parent, text=texto, bg=parent.cget("bg"), fg=cor,
        font=("Segoe UI", 9, "bold")
    )


def criar_botao(parent, texto, comando, destaque=False):
    fundo = ACCENT if destaque else PAINEL_SECUNDARIO
    frente = "#0b1020" if destaque else TEXTO
    return tk.Button(
        parent, text=texto, command=comando, bg=fundo, fg=frente,
        activebackground=ACCENT, activeforeground="#0b1020",
        relief="flat", bd=0, padx=13, pady=9,
        font=("Segoe UI", 9, "bold"), cursor="hand2"
    )
