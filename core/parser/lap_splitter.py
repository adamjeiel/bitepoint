"""
ARQUIVO: core/parser/lap_splitter.py
FASE 3: Parser (ler e limpar o CSV)

PAPEL: Separa várias voltas que vêm no mesmo arquivo.

CONTRATO: nomes, tipos e unidades estão em docs/CONTRACTS.md (não invente outros).

PRECISA FAZER:
  [ ] Detectar nova volta quando distance_m diminui
  [ ] Zerar o timestamp no início de cada volta
  [ ] Calcular lap_time_s (último timestamp - primeiro)
  [ ] Descartar voltas com menos de MIN_LAP_POINTS pontos
  [ ] Devolver list[Lap] com distance_m crescente dentro de cada volta

ESTRUTURA SUGERIDA:
  def split_laps(df: pd.DataFrame) -> list[Lap]

DEPENDE DE:
  - core/models/lap.py
  - core/constants.py

AO TERMINAR: rode `ruff check .`, `ruff format .` e `pytest`; depois solicite a revisão.
"""

import pandas as pd

from core.constants import MIN_LAP_POINTS
from core.models.lap import Lap


def split_laps(df: pd.DataFrame) -> list[Lap]:
    """Separa o DataFrame em voltas individuais detectando resets de distance_m."""
    # 1. Detectar onde a distância "reseta" (volta nova começando)
    # shift(1) pega o valor da linha anterior; se o atual for menor que o anterior, resetou
    resets = df["distance_m"].diff() < 0
    # Marca cada volta com um número (0, 1, 2...) usando soma acumulada
    lap_ids = resets.cumsum()

    voltas: list[Lap] = []
    numero = 1

    # 2. Separar o DataFrame em grupos, um por volta
    for _, grupo in df.groupby(lap_ids):
        # Pula voltas muito curtas (dados corrompidos)
        if len(grupo) < MIN_LAP_POINTS:
            continue

        # Calcula o tempo da volta: último timestamp - primeiro timestamp
        tempo = grupo["timestamp"].iloc[-1] - grupo["timestamp"].iloc[0]

        # Cria o objeto Lap
        volta = Lap(
            number=numero,
            lap_time_s=float(tempo),
            data=grupo.reset_index(drop=True),
        )
        voltas.append(volta)
        numero += 1

    return voltas
