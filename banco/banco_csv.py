import pandas as pd
import os

class BancoCSV:

    def __init__(self):
        self.indice = "apps.csv"
        self.pasta = "apps"

    def salvar(self, apps):

        os.makedirs(self.pasta, exist_ok=True)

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