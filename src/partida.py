import random

from src.baralho import Baralho


class Partida:
    """Controla as regras e o progresso de uma partida."""

    def __init__(self):
        """Cria o baralho e inicializa os indicadores da partida."""
        self._baralho = Baralho()
        self._cartas = self._baralho.obter_cartas()
        self._primeira_carta = None
        self._segunda_carta = None
        self._tentativas = 0
        self._erros = 0
        self._pontuacao = 0
        self._pares_encontrados = 0
        self._ultima_explicacao = None
        self._dicas_restantes = 2
        self._indice_sugerido = None
        self._mensagem_feedback = "Abra as cartas para investigar os casos."

    def selecionar_carta(self, indice):
        """Revela uma carta e processa o resultado da combinação."""
        if indice < 0 or indice >= len(self._cartas):
            self._mensagem_feedback = "Essa carta não está disponível."
            return "invalida"

        if self._segunda_carta is not None:
            self._mensagem_feedback = "Aguarde a combinação atual ser resolvida."
            return "aguardando"

        carta = self._cartas[indice]

        if carta.revelada or carta.encontrada:
            self._mensagem_feedback = "Essa carta já está aberta ou foi encontrada."
            return "invalida"

        seguiu_sugestao = indice == self._indice_sugerido
        self._indice_sugerido = None
        carta.revelar()

        if self._primeira_carta is None:
            self._primeira_carta = carta
            self._ultima_explicacao = None
            self._mensagem_feedback = "Caso revelado. Procure a ação responsável."
            return "primeira"

        self._segunda_carta = carta
        self._tentativas += 1

        if self._primeira_carta.combina_com(self._segunda_carta):
            self._ultima_explicacao = self._primeira_carta.explicacao
            self._primeira_carta.marcar_encontrada()
            self._segunda_carta.marcar_encontrada()
            self._pares_encontrados += 1
            self._pontuacao += 100
            if seguiu_sugestao:
                self._mensagem_feedback = "Par correto! A IA acertou. +100 pontos."
            else:
                self._mensagem_feedback = "Par correto! +100 pontos. Leia a análise do caso."
            self._limpar_selecao()
            return "acerto"

        self._erros += 1
        self._pontuacao = max(0, self._pontuacao - 10)
        if seguiu_sugestao:
            self._mensagem_feedback = "A IA errou desta vez. Par incorreto: -10 pontos."
        else:
            self._mensagem_feedback = "Par incorreto: -10 pontos. Leia as cartas antes de tentar de novo."
        return "erro"

    def pedir_dica(self):
        """Solicita à IA uma sugestão de par, que pode estar incorreta."""
        if self._primeira_carta is None:
            self._mensagem_feedback = "Abra uma carta antes de pedir uma dica à IA."
            return None

        if self._segunda_carta is not None:
            self._mensagem_feedback = "Resolva a combinação atual antes de pedir outra dica."
            return None

        if self._dicas_restantes <= 0:
            self._mensagem_feedback = "Suas duas dicas já foram usadas."
            return None

        if self._indice_sugerido is not None:
            self._mensagem_feedback = "A sugestão já está destacada. Escolha uma carta para continuar."
            return None

        indices_corretos = [
            indice
            for indice, carta in enumerate(self._cartas)
            if not carta.revelada
            and not carta.encontrada
            and carta.identificador == self._primeira_carta.identificador
        ]

        indices_incorretos = [
            indice
            for indice, carta in enumerate(self._cartas)
            if not carta.revelada
            and not carta.encontrada
            and carta.identificador != self._primeira_carta.identificador
        ]

        if not indices_corretos:
            self._mensagem_feedback = "A IA não encontrou outra carta disponível para sugerir."
            return None

        self._dicas_restantes -= 1
        self._pontuacao = max(0, self._pontuacao - 25)

        if indices_incorretos and random.random() >= 0.70:
            self._indice_sugerido = random.choice(indices_incorretos)
        else:
            self._indice_sugerido = random.choice(indices_corretos)

        self._mensagem_feedback = (
            "A IA destacou uma carta. A sugestão tem 70% de chance de estar correta."
        )
        return self._indice_sugerido

    def ocultar_par_incorreto(self):
        """Vira para baixo as cartas da combinação incorreta."""
        if self._primeira_carta is not None:
            self._primeira_carta.ocultar()

        if self._segunda_carta is not None:
            self._segunda_carta.ocultar()

        self._limpar_selecao()

    def _limpar_selecao(self):
        """Limpa as referências às cartas da jogada atual."""
        self._primeira_carta = None
        self._segunda_carta = None

    def jogador_venceu(self):
        """Retorna True quando todos os pares foram encontrados."""
        return self._pares_encontrados == len(self._cartas) // 2

    def obter_cartas(self):
        """Retorna uma cópia da lista de cartas da partida."""
        return list(self._cartas)

    def obter_tentativas(self):
        """Retorna a quantidade de tentativas realizadas."""
        return self._tentativas

    def obter_erros(self):
        """Retorna a quantidade de combinações incorretas."""
        return self._erros

    def obter_pontuacao(self):
        """Retorna a pontuação atual da partida."""
        return self._pontuacao

    def obter_pares_encontrados(self):
        """Retorna quantos pares corretos foram encontrados."""
        return self._pares_encontrados

    def obter_ultima_explicacao(self):
        """Retorna a explicação do par acertado mais recentemente."""
        return self._ultima_explicacao

    def obter_dicas_restantes(self):
        """Retorna quantas dicas da IA ainda podem ser usadas."""
        return self._dicas_restantes

    def obter_indice_sugerido(self):
        """Retorna o índice sugerido pela IA ou None se não houver sugestão."""
        return self._indice_sugerido

    def obter_mensagem_feedback(self):
        """Retorna a mensagem da ação ou resultado mais recente da partida."""
        return self._mensagem_feedback
