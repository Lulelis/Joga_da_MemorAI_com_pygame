# MemorAI | Central de Auditoria

Jogo da memória desenvolvido em Python e Pygame para a disciplina de Introdução a Algoritmos. O tema é o uso responsável da Inteligência Artificial no cotidiano.

## Integrantes

- Daniel Guerra Costa
- Lucas Elias Gonçalves Peixoto
- Nathália Ramalho Abranches de Araújo
- Rafael de Alcântara Aguiar Cruz

## Como jogar

O tabuleiro tem 16 cartas embaralhadas, formando 8 pares. Cada par associa um caso relacionado à IA a uma ação responsável. O jogador seleciona duas cartas por vez e usa a memória para encontrar as relações corretas.

### Regras

- Cada par correto vale 100 pontos.
- Cada combinação incorreta desconta 10 pontos, sem deixar a pontuação negativa. As cartas incorretas ficam visíveis por cerca de 2,2 segundos antes de serem ocultadas.
- A tecla H solicita uma dica depois que a primeira carta foi aberta. Há duas dicas por partida; cada uso desconta 25 pontos.
- A dica representa uma IA simulada com 70% de chance de sugerir uma carta do par correto. Ela pode errar.
- A partida termina quando todos os pares são encontrados, o tempo de 120 segundos acaba ou o jogador comete 20 erros.
- A maior pontuação é salva em data/recorde.txt e aparece no indicador da partida.

### Controles

- Mouse: selecionar uma carta.
- H: pedir uma dica depois de abrir uma carta.
- R: iniciar outra partida depois do resultado final.
- Esc: sair.

## Organização do código

- main.py inicia o jogo.
- src/carta.py define o objeto Carta e a regra de combinação.
- src/baralho.py cria e embaralha as cartas da partida.
- src/partida.py concentra as regras, a pontuação, as dicas e o progresso.
- src/jogo.py cria a janela Pygame, recebe os controles e desenha a interface.
- src/dados.py lê e grava o recorde.
- src/config.py guarda as configurações centrais.
- tests/test_logica.py contém testes das regras de combinação e da partida.
- docs/proposta.md registra a proposta do grupo.

## Requisitos

Python 3.12 ou compatível com a versão instalada do Pygame. As dependências estão em requirements.txt.

## Instalação e execução

No Prompt de Comando do Windows, execute a partir da pasta raiz do repositório:

    python -m venv .venv
    .venv\Scripts\activate.bat
    python -m pip install -r requirements.txt
    python main.py

No PowerShell, a ativação equivalente é:

    .\.venv\Scripts\Activate.ps1

Em um ambiente Conda já criado, ative-o antes de instalar as dependências e iniciar o jogo:

    conda activate NOME_DO_AMBIENTE
    python -m pip install -r requirements.txt
    python main.py

## Testes

Instale as dependências do requirements.txt e execute:

    python -m pytest

## Recursos e créditos

O projeto utiliza Python e a biblioteca Pygame. A interface, as cartas e os elementos gráficos são desenhados pelo próprio código; não foram incorporados arquivos externos de imagem, fonte ou som. O repositório foi iniciado a partir do template de Pygame fornecido para o trabalho da disciplina.
