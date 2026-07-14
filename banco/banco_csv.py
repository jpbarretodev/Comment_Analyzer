import pandas as pd #converte listas de dicionários em arquivos CSV e também faz o processo inverso.
import os

class BancoCSV:

    def __init__(self): #cria a pasta do CSV e o arquivo de índice
        self.indice = "apps.csv"
        self.pasta = "apps"

    def salvar(self, apps):

        #cria a pasta caso nao exista
        os.makedirs(self.pasta, exist_ok=True)

        #
        indice = []

        for i, (nome, comentarios) in enumerate(apps.items(), start=1):

            arquivo = f"{self.pasta}/{nome}.csv"

            pd.DataFrame(comentarios).to_csv(
                arquivo,
                index=False,
                encoding="utf-8-sig"
            )

            indice.append({
                "app_id": i,
                "nome": nome,
                "arquivo": arquivo
            })

        pd.DataFrame(indice).to_csv(
            self.indice,
            index=False,
            encoding="utf-8-sig"
        )

    def carregar(self, nome):

        indice = pd.read_csv(self.indice)

        linha = indice[indice["nome"] == nome]

        if linha.empty:
            raise ValueError(f"{nome} não encontrado.")

        arquivo = linha.iloc[0]["arquivo"]

        return pd.read_csv(arquivo)