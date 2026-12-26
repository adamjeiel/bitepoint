"""Teste rápido do pipeline completo com o JSON do LibreCorsa."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from core.parser.loader import load_telemetry

# Caminho pro seu arquivo (ajuste se estiver em outro lugar)
ARQUIVO = "ghost-monaco-lc26-1.27.860.json"

print(f"Carregando {ARQUIVO}...")
voltas = load_telemetry(ARQUIVO)

print("\n✅ Pipeline funcionou!")
print(f"Voltas encontradas: {len(voltas)}")

for volta in voltas:
    print(f"\n--- Volta {volta.number} ---")
    print(f"  Tempo: {volta.lap_time_s:.3f} s")
    print(f"  Pontos: {len(volta.data)}")
    print(f"  Colunas: {list(volta.data.columns)}")
    print(f"  Distância inicial: {volta.data['distance_m'].iloc[0]:.2f} m")
    print(f"  Distância final:   {volta.data['distance_m'].iloc[-1]:.2f} m")
    print(f"  Vel. máxima:       {volta.data['speed_kmh'].max():.1f} km/h")
    print(f"  Vel. mínima:       {volta.data['speed_kmh'].min():.1f} km/h")
