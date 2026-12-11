# CONTRATOS DO PROJETO (fonte da verdade)

Este documento define **nomes, tipos, unidades e assinaturas** que todos os arquivos precisam respeitar.
Se um arquivo precisar de algo diferente, **mude aqui primeiro** (e comunique os mantenedores, por issue ou PR), depois ajuste o código.

## 1. Convenções gerais

| Grandeza | Unidade | Sufixo no nome |
|---|---|---|
| Distância | metros | `_m` |
| Velocidade | km/h | `_kmh` |
| Tempo | segundos | `_s` |
| Pedais (acelerador/freio) | 0.0 a 1.0 | sem sufixo |
| Posição na pista | metros, plano horizontal (x, z) | `pos_x`, `pos_z` |

- Nomes no código **sempre em inglês**; mensagens de erro para o usuário em português.
- Sinais dos deltas (sempre **usuário menos referência**):
  - `delta_time_s > 0` -> usuário **perdeu** tempo.
  - `delta_speed_kmh > 0` -> usuário está **mais rápido** (verde no heatmap).

## 2. Regra de dependências (quem pode importar quem)

```
utils  <-  core/models  <-  core/(parser, resampler, reference, comparator, metrics)  <-  gui
                                                                tools/ também usa o core
```

- `utils/` não importa nada do projeto.
- `core/` nunca importa `gui/`.
- Dentro de `core/`: `comparator` e `reference` usam `resampler`; `metrics` usa `models`; ninguém importa `metrics` além do `summary`.

## 3. CSV de telemetria do usuário

| Coluna | Tipo | Obrigatória | Descrição |
|---|---|---|---|
| `timestamp` | float (s) | sim | Tempo desde o início do arquivo |
| `distance_m` | float | sim | Distância na volta; **volta a ~0 em cada nova volta** |
| `speed_kmh` | float | sim | Velocidade |
| `throttle` | float 0..1 | sim | Acelerador |
| `brake` | float 0..1 | sim | Freio |
| `pos_x` | float (m) | sim | Posição X no mapa (para o heatmap) |
| `pos_z` | float (m) | sim | Posição Z no mapa (para o heatmap) |
| `accel_x` | float (m/s²) | não | Aceleração lateral |

```csv
timestamp,distance_m,speed_kmh,accel_x,throttle,brake,pos_x,pos_z
0.000,0,0,0,0,0,102.4,-35.8
0.100,5,45,2.1,0.5,0,107.1,-35.2
```

## 4. DataFrames que circulam no código

**Depois do parser (`Lap.data`)**: mesmas colunas do CSV, nomes já padronizados, `timestamp` e `distance_m`
começando em 0 e **crescentes** dentro da volta, sem NaN.

**Depois do resampler**: linhas espaçadas **exatamente** `RESAMPLE_STEP_M` em `distance_m`, começando em 0;
`distance_m` é a primeira coluna; as demais colunas numéricas foram interpoladas.

**Referência (`Track.reference`)**: já reamostrada, com as colunas `REFERENCE_COLUMNS`:
`distance_m`, `speed_kmh`, `pos_x`, `pos_z`.

## 5. JSON da pista (`data/tracks/<key>.json`)

```json
{
  "key": "spa",
  "name": "Spa-Francorchamps",
  "length_m": 7004,
  "corners": [
    {"id": 1, "name": "La Source", "distance_m": 250}
  ],
  "reference": [
    {"distance_m": 0, "speed_kmh": 0, "pos_x": 0.0, "pos_z": 0.0},
    {"distance_m": 1, "speed_kmh": 85, "pos_x": 1.0, "pos_z": 0.1}
  ]
}
```

- `reference` é **gerado** por `tools/build_reference.py` (mediana do top 10% das voltas); o app só **lê**.
- `corners` e `length_m` são preenchidos à mão.
- Campo `_comment` é ignorado pelo loader.

## 6. Modelos (dataclasses em `core/models/`)

```python
@dataclass
class Corner:
    id: int
    name: str
    distance_m: float


@dataclass
class Track:
    key: str
    name: str
    length_m: float
    corners: list[Corner]
    reference: pd.DataFrame  # colunas REFERENCE_COLUMNS


@dataclass
class Lap:
    number: int
    lap_time_s: float
    data: pd.DataFrame  # ver seção 4


@dataclass
class ComparisonResult:  # todos np.ndarray do mesmo tamanho
    distance_m: np.ndarray
    user_speed_kmh: np.ndarray
    ref_speed_kmh: np.ndarray
    delta_speed_kmh: np.ndarray  # usuário - referência
    delta_time_s: np.ndarray  # acumulado, usuário - referência
    pos_x: np.ndarray  # traçado da REFERÊNCIA
    pos_z: np.ndarray


@dataclass
class AnalysisResult:
    comparison: ComparisonResult
    lap_time_s: float
    ref_lap_time_s: float
    sector_times_s: list[float]
    ref_sector_times_s: list[float]
    corner_min_speeds_kmh: dict[int, float]  # chave = Corner.id
    ref_corner_min_speeds_kmh: dict[int, float]
    braking_points_m: list[float]
    line_efficiency: float  # 1.0 = igual à referência; maior = distância extra
```

## 7. Assinaturas das funções públicas

| Arquivo | Assinatura |
|---|---|
| `utils/units.py` | `kmh_to_ms(v: float) -> float`, `ms_to_kmh(v: float) -> float`, `format_laptime(seconds: float) -> str` |
| `core/parser/csv_reader.py` | `read_csv(path: str) -> pd.DataFrame` |
| `core/parser/column_mapper.py` | `map_columns(df: pd.DataFrame) -> pd.DataFrame` |
| `core/parser/validator.py` | `validate(df: pd.DataFrame) -> None` (levanta `ValueError`) |
| `core/parser/cleaner.py` | `clean(df: pd.DataFrame) -> pd.DataFrame` |
| `core/parser/lap_splitter.py` | `split_laps(df: pd.DataFrame) -> list[Lap]` |
| `core/parser/loader.py` | `load_laps(path: str) -> list[Lap]` |
| `core/resampler.py` | `resample_by_distance(df: pd.DataFrame, step_m: float = RESAMPLE_STEP_M) -> pd.DataFrame` |
| `core/reference/track_loader.py` | `list_tracks() -> list[str]`, `load_track(key: str) -> Track` |
| `core/reference/reference_selector.py` | `select_top_laps(laps: list[Lap]) -> list[Lap]` |
| `core/reference/reference_median.py` | `build_reference(laps: list[Lap]) -> pd.DataFrame` |
| `core/comparator/aligner.py` | `align(user: pd.DataFrame, ref: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]` |
| `core/comparator/delta_time.py` | `compute_delta_time(user: pd.DataFrame, ref: pd.DataFrame) -> np.ndarray` |
| `core/comparator/delta_speed.py` | `compute_delta_speed(user: pd.DataFrame, ref: pd.DataFrame) -> np.ndarray` |
| `core/comparator/comparator.py` | `compare(user: pd.DataFrame, ref: pd.DataFrame) -> ComparisonResult` |
| `core/metrics/sector_times.py` | `sector_times(df: pd.DataFrame, length_m: float, n_sectors: int = NUM_SECTORS) -> list[float]` |
| `core/metrics/corner_speeds.py` | `min_speed_per_corner(df: pd.DataFrame, corners: list[Corner], window_m: float = CORNER_WINDOW_M) -> dict[int, float]` |
| `core/metrics/braking_points.py` | `find_braking_points(df: pd.DataFrame, threshold: float = BRAKE_THRESHOLD) -> list[float]` |
| `core/metrics/line_efficiency.py` | `line_efficiency(user_len_m: float, ref_len_m: float) -> float` |
| `core/metrics/summary.py` | `build_summary(lap: Lap, comparison: ComparisonResult, track: Track) -> AnalysisResult` |

Widgets da GUI recebem **os modelos prontos** (`ComparisonResult`, `AnalysisResult`), nunca DataFrames soltos.

## 8. Erros

- Dados inválidos -> `ValueError("mensagem clara em português")`.
- Arquivo inexistente -> `FileNotFoundError`.
- Proibido `except: pass`. A GUI captura erros e mostra em `error_dialog`.
- Sinais do worker: `result_ready(AnalysisResult)` e `failed(str)`.

## 9. Fluxo ponta a ponta

```
arquivo.csv --read_csv--> DataFrame --map_columns--> --validate--> --clean--> --split_laps--> list[Lap]
list[Lap] (+ Track.reference) --compare--> ComparisonResult --build_summary--> AnalysisResult --> GUI
```

## 10. Como alterar um contrato

1. Descreva a mudança e o motivo.
2. Atualize **este arquivo**.
3. Atualize todos os arquivos afetados (e os testes).
4. Rode `ruff check .` e `pytest`.
