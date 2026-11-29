import random

from src.carta import Carta


class Baralho:
    """Cria e organiza as cartas de uma partida."""

    def __init__(self):
        """Monta os pares contextualizados e embaralha as cartas."""
        self._cartas = []

        pares = [
            (
                1,
                "IA inventa um artigo e um DOI.",
                "Confirme a fonte em base acadêmica.",
                "Modelos de IA podem apresentar fontes inexistentes com segurança. "
                "Confirme a referência em uma fonte confiável.",
            ),
            (
                2,
                "App de IA pede contatos para criar avatar.",
                "Permita só o acesso indispensável.",
                "Compartilhar dados sem necessidade aumenta o risco à privacidade. "
                "Permita somente o acesso indispensável.",
            ),
            (
                3,
                "IA reduz nota por pausa na carreira.",
                "Audite vieses e peça revisão humana.",
                "Dados históricos podem reproduzir desigualdades. "
                "Verifique os impactos e permita revisão.",
            ),
            (
                4,
                "Voz clonada pede transferência urgente.",
                "Confirme por canal conhecido antes de agir.",
                "Uma voz convincente pode ser falsificada. "
                "A verificação independente ajuda a evitar golpes.",
            ),
                        (
                5,
                "Chatbot diz que dor no peito é apenas ansiedade.",
                "Procure atendimento profissional para sintomas graves.",
                "Um chatbot não substitui avaliação clínica. "
                "Não confie somente na IA em decisões de saúde.",
            ),
            (
                6,
                "Aluno entrega texto de IA sem revisar nem informar o uso.",
                "Revise o conteúdo e declare o apoio da IA.",
                "A IA pode errar ou reproduzir informações sem contexto. "
                "O aluno continua responsável pelo trabalho.",
            ),
            (
                7,
                "Feed mostra quase só publicações que confirmam sua opinião.",
                "Busque fontes diversas e revise suas recomendações.",
                "Sistemas de recomendação podem limitar o que vemos. "
                "Compare fontes e investigue como o conteúdo é selecionado.",
            ),
            (
                8,
                "Reconhecimento facial confunde alguém na entrada de um prédio.",
                "Peça verificação humana e possibilidade de contestar.",
                "Reconhecimento facial pode falhar e excluir pessoas. "
                "Uma identificação automática não deve ser tratada como prova.",
            ),
        ]

        for identificador, situacao, principio, explicacao in pares:
            self._cartas.append(
                Carta(identificador, "Caso", situacao, explicacao)
            )
            self._cartas.append(
                Carta(
                    identificador,
                    "Ação responsável",
                    principio,
                    explicacao,
                )
            )

        self.embaralhar()

    def embaralhar(self):
        """Mistura a ordem das cartas do baralho."""
        random.shuffle(self._cartas)

    def obter_cartas(self):
        """Retorna uma cópia da lista de cartas da partida."""
        return list(self._cartas)