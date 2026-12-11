"""
ARQUIVO: core/comparator/delta_time.py
FASE 5: Comparador (alinhar e calcular deltas)

PAPEL: Calcula o delta de TEMPO acumulado ao longo da volta.

CONTRATO: nomes, tipos e unidades estão em docs/CONTRACTS.md (não invente outros).

PRECISA FAZER:
  [ ] Tempo em cada ponto = soma de passo/velocidade (converter km/h para m/s)
  [ ] delta = tempo_usuario - tempo_ref (positivo = usuário perdeu tempo)

ESTRUTURA SUGERIDA:
  def compute_delta_time(user: pd.DataFrame, ref: pd.DataFrame) -> np.ndarray  # segundos

DEPENDE DE:
  - utils/units.py

AO TERMINAR: rode `ruff check .`, `ruff format .` e `pytest`; depois solicite a revisão.
"""
