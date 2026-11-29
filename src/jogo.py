import pygame

from src.config import ALTURA_TELA, FPS, LARGURA_TELA
from src.partida import Partida

COR_FUNDO = (24, 32, 48)
COR_CARTA_FECHADA = (54, 75, 110)
COR_CARTA_ABERTA = (236, 239, 244)
COR_PAR_ENCONTRADO = (67, 135, 105)
COR_TEXTO = (245, 245, 245)
COR_TEXTO_CARTA = (30, 38, 52)
COR_DESTAQUE = (255, 205, 92)
PAUSA_ERRO_MS = 2200
TEMPO_PARTIDA_SEGUNDOS = 120
COR_BORDA_CARTA = (110, 132, 166)


def quebrar_texto(texto, fonte, largura_maxima):
    """Divide um texto em linhas que cabem na largura indicada."""
    palavras = texto.split()
    linhas = []
    linha_atual = ""

    for palavra in palavras:
        tentativa = f"{linha_atual} {palavra}".strip()

        if fonte.size(tentativa)[0] <= largura_maxima:
            linha_atual = tentativa
        else:
            if linha_atual:
                linhas.append(linha_atual)
            linha_atual = palavra

    if linha_atual:
        linhas.append(linha_atual)

    return linhas


def desenhar_carta(
    tela,
    carta,
    retangulo,
    fonte,
    fonte_pequena,
    sugerida=False,
):
    """Desenha a carta e destaca se ela foi sugerida pela IA."""
    if carta.encontrada:
        cor = COR_PAR_ENCONTRADO
    elif carta.revelada:
        cor = COR_CARTA_ABERTA
    else:
        cor = COR_CARTA_FECHADA

    pygame.draw.rect(tela, cor, retangulo, border_radius=12)

    if sugerida:
        cor_borda = COR_DESTAQUE
        largura_borda = 5
    else:
        cor_borda = COR_BORDA_CARTA
        largura_borda = 2

    pygame.draw.rect(
        tela,
        cor_borda,
        retangulo,
        width=largura_borda,
        border_radius=12,
    )

    if not carta.revelada and not carta.encontrada:
        texto = fonte.render("MemorAI", True, COR_TEXTO)
        tela.blit(texto, texto.get_rect(center=retangulo.center))
        return

    cor_texto = COR_TEXTO if carta.encontrada else COR_TEXTO_CARTA
    categoria = fonte_pequena.render(carta.categoria, True, cor_texto)
    tela.blit(categoria, (retangulo.x + 8, retangulo.y + 8))

    linhas = quebrar_texto(carta.texto, fonte_pequena, retangulo.width - 16)
    posicao_y = retangulo.y + 34

    for linha in linhas:
        texto = fonte_pequena.render(linha, True, cor_texto)
        tela.blit(texto, (retangulo.x + 8, posicao_y))
        posicao_y += texto.get_height() + 2


def executar_jogo():
    """Abre a janela e executa a primeira versão gráfica do MemorAI."""
    pygame.init()

    tela = pygame.display.set_mode((LARGURA_TELA, ALTURA_TELA))
    pygame.display.set_caption("MemorAI | Central de Auditoria")

    relogio = pygame.time.Clock()
    fonte = pygame.font.Font(None, 30)
    fonte_pequena = pygame.font.Font(None, 20)

    partida = Partida()
    cartas = partida.obter_cartas()

    colunas = 4
    largura_carta = 190
    altura_carta = 110
    espacamento_x = 18
    espacamento_y = 12

    margem_x = (
        LARGURA_TELA
        - (colunas * largura_carta + (colunas - 1) * espacamento_x)
    ) // 2

    area_cartas_topo = 155
    area_cartas_base = 700
    quantidade_linhas = (len(cartas) + colunas - 1) // colunas

    altura_grade = (
        quantidade_linhas * altura_carta
        + (quantidade_linhas - 1) * espacamento_y
    )
    altura_area_cartas = area_cartas_base - area_cartas_topo
    inicio_y = area_cartas_topo + max(
        0,
        (altura_area_cartas - altura_grade) // 2,
    )

    retangulos = []

    for indice in range(len(cartas)):
        coluna = indice % colunas
        linha = indice // colunas

        x = margem_x + coluna * (largura_carta + espacamento_x)
        y = inicio_y + linha * (altura_carta + espacamento_y)

        retangulos.append(
            pygame.Rect(x, y, largura_carta, altura_carta)
        )

    inicio_partida = pygame.time.get_ticks()
    instante_erro = None
    rodando = True
    estado_partida = "jogando"

    while rodando:
        agora = pygame.time.get_ticks()
        tempo_decorrido = (agora - inicio_partida) // 1000
        tempo_restante = max(
            0,
            TEMPO_PARTIDA_SEGUNDOS - tempo_decorrido,
        )

        if instante_erro is not None:
            if agora - instante_erro >= PAUSA_ERRO_MS:
                partida.ocultar_par_incorreto()
                instante_erro = None

        if estado_partida == "jogando":
            if partida.jogador_venceu():
                estado_partida = "vitoria"
            elif tempo_restante == 0:
                estado_partida = "derrota"

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                rodando = False

            elif evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                if instante_erro is None and estado_partida == "jogando":
                    for indice, retangulo in enumerate(retangulos):
                        if retangulo.collidepoint(evento.pos):
                            resultado = partida.selecionar_carta(indice)

                            if resultado == "erro":
                                instante_erro = pygame.time.get_ticks()

                            break

            elif evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    rodando = False
                elif evento.key == pygame.K_h and estado_partida == "jogando":
                    partida.pedir_dica()
                elif evento.key == pygame.K_r and estado_partida != "jogando":
                    partida = Partida()
                    cartas = partida.obter_cartas()
                    inicio_partida = pygame.time.get_ticks()
                    tempo_restante = TEMPO_PARTIDA_SEGUNDOS
                    instante_erro = None
                    estado_partida = "jogando"

        tela.fill(COR_FUNDO)

        titulo = fonte.render(
            "MemorAI | Missão: auditar casos de IA",
            True,
            COR_TEXTO,
        )
        tela.blit(titulo, (20, 20))

        instrucoes = fonte_pequena.render(
            "Abra uma carta e pressione H: dica da IA, 70% confiável (pode errar).",
            True,
            COR_DESTAQUE,
        )
        tela.blit(instrucoes, (20, 65))

        status = (
            f"Pontuação: {partida.obter_pontuacao()}   "
            f"Tempo: {tempo_restante}s   "
            f"Pares: {partida.obter_pares_encontrados()}/{len(cartas) // 2}   "
            f"Tentativas: {partida.obter_tentativas()}   "
            f"Erros: {partida.obter_erros()}   "
            f"Dicas: {partida.obter_dicas_restantes()}"
        )
        texto_status = fonte_pequena.render(status, True, COR_TEXTO)
        tela.blit(texto_status, (20, 105))

        for indice, carta in enumerate(cartas):
            desenhar_carta(
                tela,
                carta,
                retangulos[indice],
                fonte,
                fonte_pequena,
                sugerida=(indice == partida.obter_indice_sugerido()),
            )

        explicacao = partida.obter_ultima_explicacao()
        mensagem_feedback = partida.obter_mensagem_feedback()

        texto_feedback = fonte_pequena.render(
            mensagem_feedback,
            True,
            COR_DESTAQUE,
        )
        tela.blit(texto_feedback, (20, 680))

        if estado_partida == "vitoria":
            mensagem_final = fonte_pequena.render(
                "Auditoria concluída! Pressione R para jogar novamente.",
                True,
                COR_DESTAQUE,
            )
            tela.blit(mensagem_final, (20, 710))
        elif estado_partida == "derrota":
            mensagem_final = fonte_pequena.render(
                "Tempo esgotado! Pressione R para tentar novamente.",
                True,
                COR_DESTAQUE,
            )
            tela.blit(mensagem_final, (20, 710))
        elif explicacao is not None:
            titulo_feedback = fonte_pequena.render(
                "ANÁLISE DO CASO:",
                True,
                COR_DESTAQUE,
            )
            tela.blit(titulo_feedback, (20, 710))

        if explicacao is not None:
            linhas_explicacao = quebrar_texto(
                explicacao,
                fonte_pequena,
                LARGURA_TELA - 40,
            )

            for indice, linha in enumerate(linhas_explicacao[:2]):
                texto_explicacao = fonte_pequena.render(
                    linha,
                    True,
                    COR_TEXTO,
                )
                tela.blit(
                    texto_explicacao,
                    (20, 736 + indice * 22),
                )

        pygame.display.flip()
        relogio.tick(FPS)

    pygame.quit()
