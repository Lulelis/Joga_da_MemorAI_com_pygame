import math

import pygame

from src.config import ALTURA_TELA, CAMINHO_RECORDE, FPS, LARGURA_TELA
from src.dados import carregar_recorde, salvar_recorde
from src.partida import Partida

COR_FUNDO = (13, 19, 32)
COR_PAINEL = (22, 31, 50)
COR_PAINEL_INTERNO = (18, 27, 44)
COR_BORDA_PAINEL = (43, 59, 83)
COR_SOMBRA = (7, 11, 20)
COR_CARTA_FECHADA = (35, 52, 80)
COR_CARTA_FECHADA_HOVER = (43, 65, 98)
COR_CARTA_CASO = (32, 83, 113)
COR_CARTA_ACAO = (72, 64, 119)
COR_PAR_ENCONTRADO = (35, 124, 96)
COR_TEXTO = (241, 245, 251)
COR_TEXTO_SECUNDARIO = (167, 181, 203)
COR_DESTAQUE = (255, 197, 87)
COR_AZUL = (91, 199, 222)
COR_ALERTA = (255, 126, 117)
PAUSA_ERRO_MS = 2200
TEMPO_PARTIDA_SEGUNDOS = 120
LIMITE_ERROS = 20
COR_BORDA_CARTA = (79, 103, 139)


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


def desenhar_brisa_hover(tela, retangulo, cor):
    """Desenha um halo suave e pulsante ao redor do card sob o mouse."""
    margem = 16
    brilho = pygame.Surface(
        (retangulo.width + margem * 2, retangulo.height + margem * 2),
        pygame.SRCALPHA,
    )

    fase = pygame.time.get_ticks() / 280
    pulsacao = (math.sin(fase) + 1) / 2
    niveis = [
        (14, int(8 + pulsacao * 10)),
        (9, int(18 + pulsacao * 18)),
        (4, int(34 + pulsacao * 24)),
    ]

    for expansao, opacidade in niveis:
        retangulo_brisa = pygame.Rect(
            margem - expansao,
            margem - expansao,
            retangulo.width + expansao * 2,
            retangulo.height + expansao * 2,
        )
        pygame.draw.rect(
            brilho,
            (*cor, opacidade),
            retangulo_brisa,
            border_radius=20,
        )

    tela.blit(brilho, (retangulo.x - margem, retangulo.y - margem))


def desenhar_carta(
    tela,
    carta,
    retangulo,
    fonte_marca,
    fonte_corpo,
    fonte_categoria,
    sugerida=False,
    em_foco=False,
):
    """Desenha uma carta com estilo e destaque para sugestão ou foco do mouse."""
    if carta.encontrada:
        cor = COR_PAR_ENCONTRADO
    elif carta.revelada:
        if carta.categoria.lower().startswith("caso"):
            cor = COR_CARTA_CASO
        else:
            cor = COR_CARTA_ACAO
    else:
        cor = COR_CARTA_FECHADA_HOVER if em_foco else COR_CARTA_FECHADA

    if em_foco and not carta.revelada and not carta.encontrada:
        cor_brisa = COR_DESTAQUE if sugerida else COR_AZUL
        desenhar_brisa_hover(tela, retangulo, cor_brisa)

    sombra = retangulo.move(0, 5)
    pygame.draw.rect(tela, COR_SOMBRA, sombra, border_radius=16)
    pygame.draw.rect(tela, cor, retangulo, border_radius=12)

    if sugerida:
        cor_borda = COR_DESTAQUE
        largura_borda = 4
    elif em_foco and not carta.encontrada and not carta.revelada:
        cor_borda = COR_AZUL
        largura_borda = 3
    elif carta.encontrada:
        cor_borda = (112, 224, 183)
        largura_borda = 2
    else:
        cor_borda = COR_BORDA_CARTA
        largura_borda = 1

    pygame.draw.rect(
        tela,
        cor_borda,
        retangulo,
        width=largura_borda,
        border_radius=12,
    )

    if not carta.revelada and not carta.encontrada:
        centro_marca = (retangulo.centerx, retangulo.y + 34)
        pygame.draw.circle(tela, (47, 70, 105), centro_marca, 17)
        pygame.draw.circle(tela, COR_AZUL, centro_marca, 17, width=2)

        letra = fonte_categoria.render("M", True, COR_TEXTO)
        tela.blit(letra, letra.get_rect(center=centro_marca))

        nome = fonte_marca.render("MEMORAI", True, COR_TEXTO)
        tela.blit(
            nome,
            nome.get_rect(center=(retangulo.centerx, retangulo.y + 70)),
        )

        legenda = fonte_categoria.render("CASO DE IA", True, COR_TEXTO_SECUNDARIO)
        tela.blit(
            legenda,
            legenda.get_rect(center=(retangulo.centerx, retangulo.y + 91)),
        )
        return

    cor_texto = COR_TEXTO
    categoria = fonte_categoria.render(carta.categoria.upper(), True, cor_texto)
    largura_etiqueta = min(retangulo.width - 20, categoria.get_width() + 16)
    etiqueta = pygame.Rect(
        retangulo.x + 9,
        retangulo.y + 8,
        largura_etiqueta,
        20,
    )
    if carta.categoria.lower().startswith("caso"):
        cor_etiqueta = (25, 65, 91)
    else:
        cor_etiqueta = (55, 48, 96)
    pygame.draw.rect(tela, cor_etiqueta, etiqueta, border_radius=8)
    tela.blit(categoria, (etiqueta.x + 8, etiqueta.y + 3))

    largura_texto = retangulo.width - 20
    linhas = quebrar_texto(carta.texto, fonte_corpo, largura_texto)
    altura_linha = fonte_corpo.get_height() + 1
    altura_disponivel = retangulo.bottom - 8 - (retangulo.y + 35)
    max_linhas = max(1, altura_disponivel // altura_linha)

    if len(linhas) > max_linhas:
        linhas = linhas[:max_linhas]
        palavras_ultima_linha = linhas[-1].split()

        while palavras_ultima_linha:
            ultima_linha = " ".join(palavras_ultima_linha)
            if fonte_corpo.size(ultima_linha + "…")[0] <= largura_texto:
                break
            palavras_ultima_linha.pop()

        if palavras_ultima_linha:
            linhas[-1] = " ".join(palavras_ultima_linha) + "…"
        else:
            linhas[-1] = "…"

    posicao_y = retangulo.y + 35

    for linha in linhas:
        texto = fonte_corpo.render(linha, True, cor_texto)
        tela.blit(texto, (retangulo.x + 10, posicao_y))
        posicao_y += altura_linha


def desenhar_cabecalho(tela, fonte_titulo, fonte_texto, fonte_etiqueta):
    """Desenha a identidade do jogo, a missão e a instrução principal."""
    painel = pygame.Rect(20, 14, LARGURA_TELA - 40, 138)
    pygame.draw.rect(tela, COR_PAINEL, painel, border_radius=18)
    pygame.draw.rect(tela, COR_BORDA_PAINEL, painel, width=1, border_radius=18)
    pygame.draw.rect(
        tela,
        COR_AZUL,
        pygame.Rect(painel.x, painel.y + 18, 4, 45),
        border_radius=3,
    )

    etiqueta = fonte_etiqueta.render(
        "CENTRAL DE AUDITORIA  /  USO RESPONSÁVEL DA IA",
        True,
        COR_AZUL,
    )
    posicao_x = painel.x + 20
    tela.blit(etiqueta, (posicao_x, painel.y + 12))

    titulo = fonte_titulo.render("MemorAI", True, COR_TEXTO)
    tela.blit(titulo, (posicao_x, painel.y + 29))

    instrucao = fonte_texto.render(
        "Encontre os pares. Pressione H para pedir uma dica da IA (70% confiável).",
        True,
        COR_TEXTO_SECUNDARIO,
    )
    tela.blit(instrucao, (posicao_x + 150, painel.y + 43))


def desenhar_indicadores(
    tela,
    partida,
    tempo_restante,
    quantidade_pares,
    recorde,
    fonte_etiqueta,
    fonte_valor,
):
    """Desenha os indicadores da partida em cartões compactos."""
    indicadores = [
        ("PONTOS", str(partida.obter_pontuacao()), COR_AZUL),
        (
            "TEMPO",
            f"{tempo_restante:02d}s",
            COR_ALERTA if tempo_restante <= 30 else COR_DESTAQUE,
        ),
        (
            "PARES",
            f"{partida.obter_pares_encontrados()}/{quantidade_pares}",
            (113, 220, 177),
        ),
        ("TENTATIVAS", str(partida.obter_tentativas()), COR_TEXTO),
        (
            "ERROS",
            f"{partida.obter_erros()}/{LIMITE_ERROS}",
            COR_ALERTA,
        ),
        ("DICAS", str(partida.obter_dicas_restantes()), (185, 154, 255)),
        ("RECORDE", str(recorde), COR_DESTAQUE),
    ]

    largura = 124
    altura = 48
    espacamento = 8
    largura_total = (
        len(indicadores) * largura
        + (len(indicadores) - 1) * espacamento
    )
    inicio_x = (LARGURA_TELA - largura_total) // 2
    posicao_y = 96

    for indice, (rotulo, valor, cor_valor) in enumerate(indicadores):
        retangulo = pygame.Rect(
            inicio_x + indice * (largura + espacamento),
            posicao_y,
            largura,
            altura,
        )
        pygame.draw.rect(tela, COR_PAINEL_INTERNO, retangulo, border_radius=11)
        pygame.draw.rect(
            tela,
            COR_BORDA_PAINEL,
            retangulo,
            width=1,
            border_radius=11,
        )

        texto_rotulo = fonte_etiqueta.render(rotulo, True, COR_TEXTO_SECUNDARIO)
        texto_valor = fonte_valor.render(valor, True, cor_valor)
        tela.blit(texto_rotulo, (retangulo.x + 10, retangulo.y + 5))
        tela.blit(texto_valor, (retangulo.x + 10, retangulo.y + 20))


def desenhar_painel_tabuleiro(tela, retangulos):
    """Desenha o painel de fundo que agrupa visualmente as cartas."""
    if not retangulos:
        return

    margem = 16
    esquerda = min(retangulo.left for retangulo in retangulos) - margem
    topo = min(retangulo.top for retangulo in retangulos) - margem
    direita = max(retangulo.right for retangulo in retangulos) + margem
    base = max(retangulo.bottom for retangulo in retangulos) + margem
    painel = pygame.Rect(esquerda, topo, direita - esquerda, base - topo)

    pygame.draw.rect(tela, COR_PAINEL, painel, border_radius=22)
    pygame.draw.rect(tela, COR_BORDA_PAINEL, painel, width=1, border_radius=22)


def desenhar_painel_feedback(
    tela,
    fonte_texto,
    fonte_etiqueta,
    feedback,
    explicacao,
):
    """Desenha a área inferior de feedback e análise do caso."""
    painel = pygame.Rect(22, 668, LARGURA_TELA - 44, 116)
    pygame.draw.rect(tela, COR_PAINEL, painel, border_radius=16)
    pygame.draw.rect(tela, COR_BORDA_PAINEL, painel, width=1, border_radius=16)
    pygame.draw.rect(
        tela,
        COR_DESTAQUE,
        pygame.Rect(painel.x, painel.y + 16, 4, 28),
        border_radius=3,
    )

    mensagem = fonte_texto.render(feedback, True, COR_DESTAQUE)
    tela.blit(mensagem, (painel.x + 16, painel.y + 12))

    if explicacao is None:
        orientacao = fonte_etiqueta.render(
            "AUDITORIA EM ANDAMENTO  •  Analise cada caso antes de decidir.",
            True,
            COR_TEXTO_SECUNDARIO,
        )
        tela.blit(orientacao, (painel.x + 16, painel.y + 55))
        return

    titulo_analise = fonte_etiqueta.render(
        "ANÁLISE DO CASO",
        True,
        COR_AZUL,
    )
    tela.blit(titulo_analise, (painel.x + 16, painel.y + 48))

    linhas = quebrar_texto(explicacao, fonte_etiqueta, painel.width - 32)
    for indice, linha in enumerate(linhas[:2]):
        texto = fonte_etiqueta.render(linha, True, COR_TEXTO)
        tela.blit(texto, (painel.x + 16, painel.y + 68 + indice * 17))


def desenhar_tela_final(
    tela,
    estado_partida,
    pontuacao,
    recorde,
    fonte_titulo,
    fonte_texto,
    motivo_derrota=None,
):
    """Desenha a tela de resultado sem alterar as regras da partida."""
    tela.fill(COR_FUNDO)

    largura_painel = 650
    altura_painel = 320
    painel = pygame.Rect(
        (LARGURA_TELA - largura_painel) // 2,
        (ALTURA_TELA - altura_painel) // 2,
        largura_painel,
        altura_painel,
    )
    pygame.draw.rect(tela, COR_PAINEL, painel, border_radius=24)

    venceu = estado_partida == "vitoria"
    cor_resultado = (113, 220, 177) if venceu else COR_DESTAQUE
    pygame.draw.rect(
        tela,
        cor_resultado,
        painel,
        width=2,
        border_radius=24,
    )

    if venceu:
        titulo = "AUDITORIA CONCLUÍDA"
        subtitulo = "Todos os pares foram encontrados."
    elif motivo_derrota == "erros":
        titulo = "LIMITE DE ERROS ATINGIDO"
        subtitulo = f"Você chegou a {LIMITE_ERROS} combinações incorretas."
    else:
        titulo = "TEMPO ESGOTADO"
        subtitulo = "O tempo acabou antes de encontrar todos os pares."

    texto_titulo = fonte_titulo.render(titulo, True, cor_resultado)
    tela.blit(
        texto_titulo,
        texto_titulo.get_rect(center=(painel.centerx, painel.y + 78)),
    )

    texto_subtitulo = fonte_texto.render(subtitulo, True, COR_TEXTO_SECUNDARIO)
    tela.blit(
        texto_subtitulo,
        texto_subtitulo.get_rect(center=(painel.centerx, painel.y + 137)),
    )

    texto_pontuacao = fonte_titulo.render(
        f"Pontuação final: {pontuacao}",
        True,
        COR_TEXTO,
    )
    tela.blit(
        texto_pontuacao,
        texto_pontuacao.get_rect(center=(painel.centerx, painel.y + 192)),
    )

    texto_recorde = fonte_texto.render(
        f"Recorde: {recorde}",
        True,
        COR_DESTAQUE,
    )
    tela.blit(
        texto_recorde,
        texto_recorde.get_rect(center=(painel.centerx, painel.y + 235)),
    )

    controles = fonte_texto.render(
        "R: jogar novamente     •     Esc: sair",
        True,
        COR_TEXTO,
    )
    tela.blit(
        controles,
        controles.get_rect(center=(painel.centerx, painel.y + 280)),
    )


def executar_jogo():
    """Abre a janela e executa a primeira versão gráfica do MemorAI."""
    pygame.init()

    tela = pygame.display.set_mode((LARGURA_TELA, ALTURA_TELA))
    pygame.display.set_caption("MemorAI | Central de Auditoria")

    relogio = pygame.time.Clock()
    fonte_titulo = pygame.font.SysFont("Segoe UI", 31, bold=True)
    fonte_marca = pygame.font.SysFont("Segoe UI", 21, bold=True)
    fonte_corpo = pygame.font.SysFont("Segoe UI", 17, bold=True)
    fonte_texto = pygame.font.SysFont("Segoe UI", 16)
    fonte_etiqueta = pygame.font.SysFont("Segoe UI", 12, bold=True)
    fonte_valor = pygame.font.SysFont("Segoe UI", 20, bold=True)

    partida = Partida()
    cartas = partida.obter_cartas()
    recorde = carregar_recorde(CAMINHO_RECORDE)

    colunas = 4
    largura_carta = 210
    altura_carta = 115
    espacamento_x = 12
    espacamento_y = 8

    margem_x = (
        LARGURA_TELA
        - (colunas * largura_carta + (colunas - 1) * espacamento_x)
    ) // 2

    area_cartas_topo = 164
    area_cartas_base = 656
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
    motivo_derrota = None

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
            elif partida.obter_erros() >= LIMITE_ERROS:
                estado_partida = "derrota"
                motivo_derrota = "erros"
            elif tempo_restante == 0:
                estado_partida = "derrota"
                motivo_derrota = "tempo"

            if estado_partida != "jogando":
                pontuacao_final = partida.obter_pontuacao()
                if pontuacao_final > recorde:
                    recorde = pontuacao_final
                    salvar_recorde(CAMINHO_RECORDE, recorde)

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
                    motivo_derrota = None

        tela.fill(COR_FUNDO)
        desenhar_cabecalho(
            tela,
            fonte_titulo,
            fonte_texto,
            fonte_etiqueta,
        )
        desenhar_indicadores(
            tela,
            partida,
            tempo_restante,
            len(cartas) // 2,
            recorde,
            fonte_etiqueta,
            fonte_valor,
        )
        desenhar_painel_tabuleiro(tela, retangulos)

        posicao_mouse = pygame.mouse.get_pos()

        for indice, carta in enumerate(cartas):
            desenhar_carta(
                tela,
                carta,
                retangulos[indice],
                fonte_marca,
                fonte_corpo,
                fonte_etiqueta,
                sugerida=(indice == partida.obter_indice_sugerido()),
                em_foco=retangulos[indice].collidepoint(posicao_mouse),
            )

        explicacao = partida.obter_ultima_explicacao()
        mensagem_feedback = partida.obter_mensagem_feedback()
        desenhar_painel_feedback(
            tela,
            fonte_texto,
            fonte_etiqueta,
            mensagem_feedback,
            explicacao,
        )

        if estado_partida != "jogando":
            desenhar_tela_final(
                tela,
                estado_partida,
                partida.obter_pontuacao(),
                recorde,
                fonte_titulo,
                fonte_texto,
                motivo_derrota,
            )

        pygame.display.flip()
        relogio.tick(FPS)

    pygame.quit()
