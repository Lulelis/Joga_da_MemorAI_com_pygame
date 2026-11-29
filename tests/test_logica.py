"""Testes das regras centrais do jogo MemorAI."""

from src.carta import Carta
from src import partida as modulo_partida
from src.baralho import Baralho
from src.partida import Partida


def localizar_indice(partida, identificador, categoria):
    """Localiza uma carta pelo identificador do par e por sua categoria."""
    for indice, carta in enumerate(partida.obter_cartas()):
        if carta.identificador == identificador and carta.categoria == categoria:
            return indice

    raise AssertionError(
        f"Carta do par {identificador}, categoria {categoria!r}, não encontrada."
    )


def obter_ids_dos_pares(partida):
    """Retorna os identificadores únicos dos pares sorteados na partida."""
    return list(
        dict.fromkeys(
            carta.identificador for carta in partida.obter_cartas()
        )
    )


def test_baralho_cria_oito_pares_com_dezesseis_cartas():
    """Confere o tamanho do tabuleiro após sortear os pares do JSON."""
    cartas = Baralho().obter_cartas()
    identificadores = {carta.identificador for carta in cartas}

    assert len(cartas) == 16
    assert len(identificadores) == 8

    for identificador in identificadores:
        categorias = {
            carta.categoria
            for carta in cartas
            if carta.identificador == identificador
        }
        assert categorias == {"Caso", "Ação responsável"}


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
    identificador = obter_ids_dos_pares(partida)[0]
    indice_caso = localizar_indice(partida, identificador, "Caso")
    indice_acao = localizar_indice(
        partida,
        identificador,
        "Ação responsável",
    )

    assert partida.selecionar_carta(indice_caso) == "primeira"
    assert partida.selecionar_carta(indice_acao) == "acerto"
    assert partida.obter_tentativas() == 1
    assert partida.obter_pares_encontrados() == 1
    assert partida.obter_pontuacao() == 100
    assert partida.obter_ultima_explicacao() is not None


def test_erro_reduz_pontos_e_pode_ser_resolvido_ocultando_as_cartas():
    """Conta um par incorreto e permite virar as duas cartas para baixo."""
    partida = Partida()
    ids = obter_ids_dos_pares(partida)
    id_correto, id_caso_errado, id_acao_errada = ids[:3]
    indice_caso_correto = localizar_indice(partida, id_correto, "Caso")
    indice_acao_correta = localizar_indice(
        partida,
        id_correto,
        "Ação responsável",
    )
    indice_outro_caso = localizar_indice(partida, id_caso_errado, "Caso")
    indice_outra_acao = localizar_indice(
        partida,
        id_acao_errada,
        "Ação responsável",
    )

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

    identificadores = obter_ids_dos_pares(partida)

    for identificador in identificadores:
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
    assert partida.obter_pares_encontrados() == len(identificadores)


def test_dica_simulada_pode_errar_e_informa_o_jogador(monkeypatch):
    """Confere que a dica pode apontar um caso incorreto e dá feedback."""
    partida = Partida()
    identificador = obter_ids_dos_pares(partida)[0]
    indice_caso = localizar_indice(partida, identificador, "Caso")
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


def test_dica_correta_desconta_pontos_e_reduz_usos(monkeypatch):
    """Confere o custo da dica quando a sugestão aponta o par correto."""
    partida = Partida()
    id_primeiro, id_segundo = obter_ids_dos_pares(partida)[:2]
    indice_caso_1 = localizar_indice(partida, id_primeiro, "Caso")
    indice_acao_1 = localizar_indice(
        partida,
        id_primeiro,
        "Ação responsável",
    )
    indice_caso_2 = localizar_indice(partida, id_segundo, "Caso")

    partida.selecionar_carta(indice_caso_1)
    partida.selecionar_carta(indice_acao_1)
    partida.selecionar_carta(indice_caso_2)

    # Fixa o ramo correto e escolhe a carta correspondente ao segundo caso.
    monkeypatch.setattr(modulo_partida.random, "random", lambda: 0.0)
    monkeypatch.setattr(
        modulo_partida.random,
        "choice",
        lambda opcoes: opcoes[0],
    )

    indice_sugerido = partida.pedir_dica()
    carta_sugerida = partida.obter_cartas()[indice_sugerido]

    assert carta_sugerida.identificador == id_segundo
    assert partida.obter_pontuacao() == 75
    assert partida.obter_dicas_restantes() == 1
    assert partida.selecionar_carta(indice_sugerido) == "acerto"
