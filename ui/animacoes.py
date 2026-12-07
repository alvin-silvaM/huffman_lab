class Animacoes:
    """Controla a apresentação gradual das etapas da construção."""

    def __init__(self, janela, ao_mudar_etapa, intervalo=650):
        self.janela = janela
        self.ao_mudar_etapa = ao_mudar_etapa
        self.intervalo = intervalo
        self.executando = False
        self.indice = 0
        self.total = 0
        self._agendamento = None

    def iniciar(self, total, indice_atual=0):
        self.parar()
        self.total = total
        self.indice = indice_atual
        if self.total <= 0:
            return
        self.executando = True
        self._avancar()

    def _avancar(self):
        if not self.executando:
            return
        self.ao_mudar_etapa(self.indice)
        if self.indice >= self.total - 1:
            self.parar()
            return
        self.indice += 1
        self._agendamento = self.janela.after(self.intervalo, self._avancar)

    def parar(self):
        self.executando = False
        if self._agendamento is not None:
            self.janela.after_cancel(self._agendamento)
            self._agendamento = None
