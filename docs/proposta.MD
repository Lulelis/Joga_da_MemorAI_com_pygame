# Proposta do jogo MemorAI

## 1. Nome do jogo

MemorAI | Central de Auditoria.

## 2. Integrantes

- Daniel Guerra Costa
- Lucas Elias Gonçalves Peixoto
- Nathália Ramalho Abranches de Araújo
- Rafael de Alcântara Aguiar Cruz

## 3. Tema

Inteligência Artificial no cotidiano, com foco na confiabilidade dos sistemas inteligentes e no uso responsável da IA.

O tema faz parte da mecânica principal: o jogador relaciona situações de uso da IA a ações responsáveis. Uma dica simulada também pode errar, incentivando o jogador a avaliar criticamente a recomendação recebida.

## 4. Tipo de jogo

Jogo da memória com pares temáticos de caso e ação responsável.

## 5. Descrição

O tabuleiro apresenta 16 cartas viradas para baixo, organizadas em 8 pares. Cada par combina um caso cotidiano envolvendo Inteligência Artificial com uma resposta responsável. O jogador revela duas cartas por vez, interpreta os textos e tenta encontrar a relação correta. Os casos abordam confiabilidade de informações, privacidade, vieses, golpes com voz clonada, saúde, transparência no uso de conteúdo, recomendações e reconhecimento facial.

## 6. Objetivo

Encontrar os oito pares antes que o tempo acabe ou que o limite de erros seja atingido, buscando uma pontuação alta e usando poucas dicas.

## 7. Regras

1. Cada partida embaralha as 16 cartas, que formam oito pares.
2. O jogador seleciona as cartas com o mouse. Cada par correto permanece visível e vale 100 pontos.
3. Uma combinação incorreta conta como erro, desconta 10 pontos e deixa as cartas abertas por aproximadamente 2,2 segundos antes de ocultá-las. A pontuação não fica abaixo de zero.
4. A tecla H solicita uma dica depois da abertura da primeira carta. Há duas dicas por partida; cada uso desconta 25 pontos.
5. A dica é uma simulação: há 70% de chance de sugerir a outra carta do par e 30% de chance de indicar uma carta incorreta.
6. A partida dura até 120 segundos e termina também quando todos os pares forem encontrados ou quando forem cometidos 20 erros.
7. O recorde é salvo em arquivo local e carregado nas partidas seguintes.

## 8. Condição de vitória

Encontrar os oito pares antes de o tempo acabar e antes de atingir 20 erros.

## 9. Condições de derrota e encerramento

O jogador perde quando o tempo de 120 segundos acaba ou ao atingir 20 combinações incorretas. A partida é concluída com vitória quando todos os pares são encontrados. A tela final mostra o resultado e a pontuação; R inicia outra partida e Esc encerra o jogo.

## 10. Elementos e informações da tela

- Cartas de caso e de ação responsável.
- Pontuação atual, tempo restante, pares encontrados, tentativas, erros, dicas restantes e recorde.
- Destaque visual para a carta sugerida pela dica simulada.
- Feedback textual sobre acertos, erros e dicas, além da explicação educativa do par encontrado.

## 11. Controles

- Mouse: abrir cartas.
- H: solicitar uma dica após abrir a primeira carta.
- R: iniciar outra partida quando a tela de resultado estiver aberta.
- Esc: sair.

## 12. Organização planejada e conceitos de programação

O jogo é organizado em classes e módulos: Carta representa uma carta; Baralho cria, guarda e embaralha as cartas; Partida mantém as regras e o progresso; jogo.py controla a janela e o loop do Pygame; dados.py lê e grava o recorde. A lista de objetos Carta representa o tabuleiro, e os identificadores relacionam as duas cartas de cada par.

## 13. Escopo mínimo entregue

A versão atual possui oito pares por partida, sorteados de um banco JSON com 16 casos, interação por mouse, temporizador, pontuação, dicas simuladas, feedback temático, condição de vitória, derrotas por tempo ou limite de erros e persistência do recorde. A cada nova partida, oito casos são sorteados sem repetição e as cartas são embaralhadas.

## 14. Melhorias futuras

- Ampliar o banco de casos e manter equilíbrio entre os temas sorteados.
- Acrescentar sons e pequenas animações para acertos, erros e dicas.
- Avaliar novos níveis ou modos de jogo depois da validação da versão mínima.

## 15. Recursos e créditos

O projeto utiliza Python e a biblioteca Pygame. A interface e as cartas são desenhadas pelo código; não foram incorporados arquivos externos de imagem, fonte ou som. O desenvolvimento começou a partir do template de Pygame fornecido para o trabalho da disciplina.
