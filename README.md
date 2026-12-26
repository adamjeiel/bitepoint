# BitePoint

**Lap telemetry analyzer for GT3 sim racing.** Import a lap, compare it against a reference lap, and see exactly where you gain or lose time.

![Status: early development](https://img.shields.io/badge/status-early%20development-orange)
![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue)
![License: MIT](https://img.shields.io/badge/license-MIT-green)
![Platform: Linux](https://img.shields.io/badge/platform-Linux-lightgrey)

> 🚧 **BitePoint is under active development and is not runnable yet.** The data layer (utilities, models, parser) is being built bottom-up; the comparison engine, metrics and GUI come next. See [Project status](#project-status).

## What it does

BitePoint is a free and open-source desktop app for Linux. You pick a track and import a telemetry file. The app compares your lap with a **reference lap** (the point-by-point median of the fastest 10% of laps recorded on that track) and shows a dashboard with:

- **Track heatmap**: the circuit colored by speed delta (green = faster than the reference, red = slower).
- **Speed overlay**: your speed vs. the reference, over distance.
- **Cumulative time delta**: where along the lap you gained or lost time.
- **Metrics**: sector times, minimum speed in each corner, braking points and line efficiency (extra distance driven).

Screenshots will be added once the GUI exists.

## How it works

```
telemetry file ──► parser ──► comparator ──► metrics ──► GUI
 (CSV / JSON)     read, map    align on a     sectors,     heatmap,
                  columns,     distance grid, corner       charts,
                  validate,    compute        speeds,       tables
                  clean,       deltas         braking
                  split laps                  points
```

1. **Startup:** the app loads the list of tracks from `data/tracks/`.
2. **Input:** the user picks a track and imports a telemetry file.
3. **Parsing** (`core/parser`): read, standardize column names, validate, clean and split the file into laps.
4. **Comparison** (`core/comparator`): resample the lap by distance and align it with the track's reference lap.
5. **Analysis** (`core/metrics`): sector times, corner speeds, braking points, line efficiency.
6. **Visualization** (`gui`): heatmap, overlaid charts and a corners table.

The reference lap is **not computed by the app**. It is generated once per track by `tools/build_reference.py` from many fast laps and stored in the track's JSON file.

## Input data

Telemetry is expected as a CSV with these columns (units are fixed: meters, km/h, seconds):

| Column | Required | Description |
|---|---|---|
| `timestamp` | yes | Seconds since the start of the file |
| `distance_m` | yes | Distance within the lap; returns to ~0 on every new lap |
| `speed_kmh` | yes | Speed in km/h |
| `throttle` | yes | Throttle pedal, 0.0 to 1.0 |
| `brake` | yes | Brake pedal, 0.0 to 1.0 |
| `pos_x`, `pos_z` | yes | Position on the track map, in meters (used by the heatmap) |
| `accel_x` | no | Lateral acceleration in m/s² |

```csv
timestamp,distance_m,speed_kmh,accel_x,throttle,brake,pos_x,pos_z
0.000,0,0,0,0,0,102.4,-35.8
0.100,5,45,2.1,0.5,0,107.1,-35.2
```

A reader for lap files exported by the [LibreCorsa](https://docs.librecorsa.org/playing/telemetry/) racing sim (JSON) is also included (`core/parser/json_reader.py`).

**Sign convention:** every delta is *you minus the reference*. `delta_time_s > 0` means you lost time; `delta_speed_kmh > 0` means you were faster.

The full specification (names, types, units, function signatures) lives in [`docs/CONTRACTS.md`](docs/CONTRACTS.md).

## Tech stack

| Purpose | Technology |
|---|---|
| Language | Python 3.10+ |
| GUI | PyQt6 |
| Charts | Matplotlib (embedded in Qt) |
| Data | pandas + NumPy |
| Code quality | Ruff (lint + format) and pytest |
| Storage | JSON (tracks and references), CSV/JSON (user input) |

## Getting started

```bash
git clone https://github.com/adamjeiel/bitepoint.git
cd bitepoint
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Everyday commands:

```bash
ruff check .          # look for errors and bad practices
ruff format .         # format the code
pytest                # run the tests
python main.py        # run the app (available once the GUI is implemented)
```

## Project structure

```
bitepoint/
├── main.py                  # Entry point
├── pyproject.toml           # Ruff and pytest configuration
├── docs/                    # CONTRACTS.md and ROADMAP.md
├── core/                    # Logic, no GUI code
│   ├── constants.py
│   ├── resampler.py         # Distance-based resampling (shared)
│   ├── models/              # Corner, Track, Lap, ComparisonResult, AnalysisResult
│   ├── parser/              # Read, map, validate, clean, split laps
│   ├── reference/           # Load tracks and build the reference lap
│   ├── comparator/          # Align laps and compute deltas
│   └── metrics/             # Sectors, corner speeds, braking, line efficiency
├── gui/                     # PyQt6 interface
│   ├── widgets/             # Small pieces (charts, cards, table)
│   ├── dialogs/             # File and error dialogs
│   └── workers/             # Background analysis thread
├── tools/
│   └── build_reference.py   # Builds a track's reference JSON (runs outside the app)
├── data/
│   ├── tracks/              # One JSON per track
│   └── samples/             # Sample telemetry
├── utils/                   # Helper functions
└── tests/                   # pytest suite
```

Dependency rule: `utils ← core/models ← core/* ← gui`. The `core/` package never imports `gui/`.

## Project status

The project is built bottom-up, one small file at a time, following [`docs/ROADMAP.md`](docs/ROADMAP.md).

| Phase | Scope | Status |
|---|---|---|
| 1 | Utilities (units, math, files, logging) | Done |
| 2 | Data models and constants | In progress |
| 3 | Parser (read, map, validate, clean, split laps) | In progress |
| 4 | Resampler and reference lap | Not started |
| 5 | Comparator (alignment and deltas) | Not started |
| 6 | Metrics | Not started |
| 7 | GUI widgets | Not started |
| 8 | GUI assembly and entry point | Not started |
| 9 | Test suite | Not started |

Known gaps:

- The five track files in `data/tracks/` (Interlagos, Monza, Nürburgring, Silverstone, Spa) are scaffolds. Their `length_m`, `corners` and `reference` data still need to be filled in with `tools/build_reference.py`.
- Real telemetry samples (with `pos_x` and `pos_z`) are still needed to test the app end to end.

## Contributing

Contributions are welcome. Read [`CONTRIBUTING.md`](CONTRIBUTING.md) and [`docs/CONTRACTS.md`](docs/CONTRACTS.md) first, then pick a task from the roadmap or open an issue.

The repository follows a **guided development** workflow: the human contributor writes the code, and AI agents act as mentor and reviewer (see [`AGENTS.md`](AGENTS.md)). Whoever opens a pull request is responsible for understanding and explaining their code.

> Note: most internal documentation (`docs/`, `CONTRIBUTING.md`, `AGENTS.md`, source file headers) is currently written in Brazilian Portuguese. Code identifiers are in English.

## License

[MIT](LICENSE)
