<h1 align="center">🧠 MemorAI | Central de Auditoria</h1>

<p align="center"><strong>Um jogo da memória sobre Inteligência Artificial no cotidiano e uso responsável.</strong></p>

<p align="center">
  <img src="https://img.shields.io/badge/status-em%20desenvolvimento-yellow" alt="Status: em desenvolvimento">
  <img src="https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white" alt="Python 3.12">
  <img src="https://img.shields.io/badge/Pygame-jogo%202D-14B8A6" alt="Jogo Pygame 2D">
  <img src="https://img.shields.io/badge/idioma-pt--BR-2ea44f" alt="Idioma: português brasileiro">
  <img src="https://img.shields.io/badge/tabuleiro-4x4-8A63D2" alt="Tabuleiro 4 por 4">
  <img src="https://img.shields.io/badge/pares-8-blueviolet" alt="Oito pares">
  <img src="https://img.shields.io/badge/testes-pytest-0A9EDC" alt="Testes com pytest">
</p>

> ℹ️ **Sobre o projeto**<br>
> MemorAI é um jogo da memória em que cada par relaciona um caso envolvendo Inteligência Artificial a uma ação responsável. A mecânica também inclui dicas de uma IA simulada, que pode errar.

## 📌 Visão geral

| Característica | Descrição |
|---|---|
| 🎯 Tema | Aplicações e uso responsável da IA no cotidiano |
| 🎮 Gênero | Jogo da memória temático |
| 🧩 Tabuleiro | 16 cartas em uma grade 4x4, formando 8 pares |
| 🖱️ Interação | Seleção de cartas pelo mouse |
| ⏱️ Duração | Até 120 segundos por partida |
| 🏁 Encerramento | Vitória ao achar todos os pares; derrota pelo tempo ou por 20 erros |
| 🏆 Recorde | Melhor pontuação salva localmente em data/recorde.txt |
| 👥 Equipe | 4 integrantes |

## 🎓 Integrantes

| Integrante |
|---|
| Daniel Guerra Costa |
| Lucas Elias Gonçalves Peixoto |
| Nathália Ramalho Abranches de Araújo |
| Rafael de Alcântara Aguiar Cruz |

## 🎲 Como jogar

Investigue os casos: revele duas cartas e encontre a ação responsável que corresponde à situação de IA. Use a memória para formar os pares e leia a análise educativa após cada acerto.

### Regras e pontuação

| Elemento | Regra |
|---|---|
| ✅ Par correto | Mantém as cartas abertas e soma 100 pontos. |
| ❌ Combinação incorreta | Conta um erro e desconta 10 pontos. As cartas ficam abertas por cerca de 2,2 segundos; a pontuação não fica negativa. |
| 🤖 Dica da IA | Pressione H depois de abrir uma carta. A dica tem 70% de chance de apontar o par correto e pode errar. |
| 💡 Limite de dicas | Cada partida permite duas dicas; cada uso desconta 25 pontos. |
| ⏳ Tempo | A partida dura até 120 segundos. |
| 🚨 Limite de erros | A partida termina ao atingir 20 combinações incorretas. |
| 🏆 Vitória | Encontre todos os oito pares antes do encerramento. |
| 💾 Recorde | Ao final, a pontuação é salva se superar o recorde anterior. |

### Controles

| Controle | Ação |
|---|---|
| 🖱️ Clique esquerdo | Abrir uma carta |
| H | Solicitar uma dica após abrir a primeira carta |
| R | Jogar novamente na tela de resultado |
| Esc | Sair do jogo |

## 🧠 Casos de auditoria

Os oito pares atuais tratam de confiabilidade de fontes, privacidade, vieses, golpes com voz clonada, saúde, transparência no uso de conteúdo, recomendações personalizadas e reconhecimento facial. Cada caso vem acompanhado por uma ação responsável e uma explicação educativa.

O banco data/casos.json contém 16 pares temáticos. A cada nova partida, o Baralho sorteia oito pares sem repetição, cria as cartas e embaralha o tabuleiro. Ao reiniciar com R, um novo sorteio é feito.

## 🗂️ Organização do projeto

| Arquivo ou pasta | Responsabilidade |
|---|---|
| main.py | Inicia a aplicação. |
| src/carta.py | Define a classe Carta e o comportamento individual de cada carta. |
| src/baralho.py | Valida o banco JSON, sorteia os pares da partida e embaralha as cartas. |
| src/partida.py | Controla combinações, pontuação, erros, dicas e progresso. |
| src/jogo.py | Abre a janela Pygame, processa eventos e desenha a interface. |
| src/dados.py | Carrega e salva a pontuação recorde. |
| src/config.py | Centraliza configurações e caminhos. |
| data/recorde.txt | Guarda o recorde local. |
| data/casos.json | Banco de 16 casos temáticos usado para montar as partidas. |
| tests/test_logica.py | Testa combinações, partida, pontuação, vitória e dica simulada. |
| docs/proposta.md | Registra a proposta e as regras planejadas para o jogo. |

## 🚀 Instalação e execução

Use Python 3.12 e execute os comandos a partir da pasta raiz do repositório.

### Windows com ambiente virtual

No PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python main.py
```

### Conda

Ative o ambiente Conda escolhido e instale as dependências do projeto:

```text
conda activate NOME_DO_AMBIENTE
python -m pip install -r requirements.txt
python main.py
```

## 🧪 Testes

Com o ambiente do projeto ativado, execute na raiz do repositório:

```text
python -m pytest
```

## 📚 Documentação

- [Proposta do jogo](docs/proposta.md)
- [Dependências](requirements.txt)

## 🙌 Recursos e créditos

- **Tecnologia:** Python e biblioteca Pygame, listada em requirements.txt.
- **Interface e cartas:** desenhadas pelo código; esta versão não incorpora imagens, fontes ou sons externos.
- **Estrutura inicial:** template Pygame fornecido para o trabalho da disciplina.
