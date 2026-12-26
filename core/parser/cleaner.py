"""
ARQUIVO: core/parser/cleaner.py
FASE 3: Parser (ler e limpar o CSV)

PAPEL: Limpa os dados.

CONTRATO: nomes, tipos e unidades estão em docs/CONTRACTS.md (não invente outros).

PRECISA FAZER:
  [ ] Tratar valores faltantes (NaN)
  [ ] Remover linhas duplicadas
  [ ] Ordenar por timestamp

ESTRUTURA SUGERIDA:
  def clean(df: pd.DataFrame) -> pd.DataFrame

AO TERMINAR: rode `ruff check .`, `ruff format .` e `pytest`; depois solicite a revisão.
"""

import pandas as pd


def clean(df: pd.DataFrame) -> pd.DataFrame:
    """Remove duplicatas, ordena por timestamp e preenche valores faltantes."""
    # 1. Remover linhas duplicadas (mesmo timestamp registrado duas vezes)
    df = df.drop_duplicates(subset=["timestamp"])

    # 2. Ordenar por timestamp (garantir ordem cronológica)
    df = df.sort_values("timestamp").reset_index(drop=True)

    # 3. Interpolar valores faltantes nas colunas numéricas contínuas
    colunas_continuas = [
        "distance_m",
        "speed_kmh",
        "pos_x",
        "pos_z",
        "accel_x",
    ]
    df[colunas_continuas] = df[colunas_continuas].interpolate(method="linear")

    # 4. Preencher throttle e brake com 0 (se não tem dado, assume solto)
    df["throttle"] = df["throttle"].fillna(0)
    df["brake"] = df["brake"].fillna(0)

    # 5. Remover NaNs restantes nas bordas (interpolação não preenche as pontas)
    df = df.dropna(subset=["distance_m", "speed_kmh"])

    return df
