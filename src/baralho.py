import json
import random
from pathlib import Path

from src.carta import Carta


class Baralho:
    """Carrega casos do JSON, sorteia pares e monta as cartas da partida."""

    def __init__(self, caminho_casos=None, quantidade_pares=8):
        """Carrega o banco, sorteia pares e embaralha suas cartas.

        Parâmetros:
            caminho_casos (str | Path | None): caminho opcional do arquivo JSON.
                Quando omitido, usa data/casos.json na raiz do projeto.
            quantidade_pares (int): número de pares a sortear para a partida.

        Levanta:
            TypeError: se quantidade_pares não for um inteiro.
            ValueError: se quantidade_pares for menor que 1 ou o JSON for inválido.
            FileNotFoundError: se o arquivo de casos não existir.
        """
        if not isinstance(quantidade_pares, int) or isinstance(
            quantidade_pares,
            bool,
        ):
            raise TypeError("quantidade_pares deve ser um número inteiro.")

        if quantidade_pares < 1:
            raise ValueError("quantidade_pares deve ser pelo menos 1.")

        if caminho_casos is None:
            caminho_casos = (
                Path(__file__).resolve().parent.parent
                / "data"
                / "casos.json"
            )

        self._caminho_casos = Path(caminho_casos)
        self._quantidade_pares = quantidade_pares
        casos = self._carregar_casos()
        pares_sorteados = random.sample(casos, self._quantidade_pares)

        self._cartas = []
        for caso in pares_sorteados:
            identificador = caso["id"]
            explicacao = caso["explicacao"]

            self._cartas.append(
                Carta(
                    identificador,
                    "Caso",
                    caso["caso"],
                    explicacao,
                )
            )
            self._cartas.append(
                Carta(
                    identificador,
                    "Ação responsável",
                    caso["acao_responsavel"],
                    explicacao,
                )
            )

        self.embaralhar()

    def _carregar_casos(self):
        """Lê e valida o banco JSON antes do sorteio.

        Retorno:
            list[dict]: casos com id, tema, situação, ação e explicação.

        Levanta:
            FileNotFoundError: se o arquivo não for encontrado.
            ValueError: se a estrutura ou os dados não respeitarem o formato.
        """
        try:
            with self._caminho_casos.open("r", encoding="utf-8") as arquivo:
                casos = json.load(arquivo)
        except json.JSONDecodeError as erro:
            raise ValueError(
                f"O arquivo de casos contém JSON inválido: {self._caminho_casos}"
            ) from erro

        if not isinstance(casos, list):
            raise ValueError("O arquivo JSON deve conter uma lista de casos.")

        if len(casos) < self._quantidade_pares:
            raise ValueError(
                "O banco precisa ter pelo menos "
                f"{self._quantidade_pares} casos para esta partida."
            )

        identificadores = set()
        campos_textuais = (
            "tema",
            "caso",
            "acao_responsavel",
            "explicacao",
        )

        for indice, caso in enumerate(casos, start=1):
            if not isinstance(caso, dict):
                raise ValueError(f"O item {indice} do JSON não é um objeto.")

            identificador = caso.get("id")
            if not isinstance(identificador, int) or isinstance(
                identificador,
                bool,
            ):
                raise ValueError(f"O item {indice} precisa ter um id inteiro.")

            if identificador in identificadores:
                raise ValueError(f"O id {identificador} aparece mais de uma vez.")
            identificadores.add(identificador)

            for campo in campos_textuais:
                valor = caso.get(campo)
                if not isinstance(valor, str) or not valor.strip():
                    raise ValueError(
                        f"O item {indice} precisa preencher o campo '{campo}'."
                    )

        return casos

    def embaralhar(self):
        """Mistura a ordem das cartas do baralho da partida."""
        random.shuffle(self._cartas)

    def obter_cartas(self):
        """Retorna uma cópia da lista de cartas da partida."""
        return list(self._cartas)
