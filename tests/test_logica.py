"""Testes das regras centrais do jogo MemorAI."""

from src.carta import Carta
from src import partida as modulo_partida
from src.partida import Partida


def localizar_indice(partida, identificador, categoria):
    """Localiza uma carta pelo identificador do par e por sua categoria."""
    for indice, carta in enumerate(partida.obter_cartas()):
        if carta.identificador == identificador and carta.categoria == categoria:
            return indice

    raise AssertionError(
        f"Carta do par {identificador}, categoria {categoria!r}, não encontrada."
    )


def test_cartas_combinam_quando_sao_do_mesmo_par_e_categorias_diferentes():
    """Aceita a combinação entre um caso e sua ação responsável."""
    caso = Carta(1, "Caso", "A IA inventou uma fonte.")
    acao = Carta(1, "Ação responsável", "Verifique a fonte.")

    assert caso.combina_com(acao) is True


def test_cartas_nao_combinam_quando_sao_de_pares_diferentes():
    """Rejeita cartas cujo identificador representa outro caso."""
    caso = Carta(1, "Caso", "A IA inventou uma fonte.")
    acao = Carta(2, "Ação responsável", "Proteja seus dados.")

    assert caso.combina_com(acao) is False


def test_acerto_atualiza_tentativas_pares_pontuacao_e_explicacao():
    """Registra o acerto e conserva a explicação correspondente ao par."""
    partida = Partida()
    indice_caso = localizar_indice(partida, 1, "Caso")
    indice_acao = localizar_indice(partida, 1, "Ação responsável")

    assert partida.selecionar_carta(indice_caso) == "primeira"
    assert partida.selecionar_carta(indice_acao) == "acerto"
    assert partida.obter_tentativas() == 1
    assert partida.obter_pares_encontrados() == 1
    assert partida.obter_pontuacao() == 100
    assert partida.obter_ultima_explicacao() is not None


def test_erro_reduz_pontos_e_pode_ser_resolvido_ocultando_as_cartas():
    """Conta um par incorreto e permite virar as duas cartas para baixo."""
    partida = Partida()
    indice_caso_correto = localizar_indice(partida, 1, "Caso")
    indice_acao_correta = localizar_indice(partida, 1, "Ação responsável")
    indice_outro_caso = localizar_indice(partida, 2, "Caso")
    indice_outra_acao = localizar_indice(partida, 3, "Ação responsável")

    partida.selecionar_carta(indice_caso_correto)
    partida.selecionar_carta(indice_acao_correta)
    partida.selecionar_carta(indice_outro_caso)
    resultado = partida.selecionar_carta(indice_outra_acao)

    assert resultado == "erro"
    assert partida.obter_tentativas() == 2
    assert partida.obter_erros() == 1
    assert partida.obter_pontuacao() == 90

    partida.ocultar_par_incorreto()

    cartas = partida.obter_cartas()
    assert cartas[indice_caso_correto].encontrada is True
    assert cartas[indice_outro_caso].revelada is False
    assert cartas[indice_outra_acao].revelada is False


def test_jogador_vence_ao_encontrar_todos_os_pares():
    """Reconhece a vitória após combinar os oito pares do baralho."""
    partida = Partida()

    for identificador in range(1, 9):
        indice_caso = localizar_indice(partida, identificador, "Caso")
        indice_acao = localizar_indice(
            partida,
            identificador,
            "Ação responsável",
        )
        partida.selecionar_carta(indice_caso)
        resultado = partida.selecionar_carta(indice_acao)
        assert resultado == "acerto"

    assert partida.jogador_venceu() is True
    assert partida.obter_pares_encontrados() == 8


def test_dica_simulada_pode_errar_e_informa_o_jogador(monkeypatch):
    """Confere que a dica pode apontar um caso incorreto e dá feedback."""
    partida = Partida()
    indice_caso = localizar_indice(partida, 1, "Caso")
    primeira_carta = partida.obter_cartas()[indice_caso]
    partida.selecionar_carta(indice_caso)

    # Fixa a escolha aleatória para exercitar o ramo em que a IA erra.
    monkeypatch.setattr(modulo_partida.random, "random", lambda: 0.99)
    monkeypatch.setattr(
        modulo_partida.random,
        "choice",
        lambda opcoes: opcoes[0],
    )

    indice_sugerido = partida.pedir_dica()
    carta_sugerida = partida.obter_cartas()[indice_sugerido]

    assert carta_sugerida.identificador != primeira_carta.identificador
    assert partida.obter_dicas_restantes() == 1
    assert partida.selecionar_carta(indice_sugerido) == "erro"
    assert "IA errou" in partida.obter_mensagem_feedback()
