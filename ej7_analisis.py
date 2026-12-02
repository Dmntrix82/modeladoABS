"""
TP3 - Ejercicio 7: Comportamiento colectivo y flocking (modelo Boids)
Análisis de BehaviorSpace con pandas y matplotlib.
Autor: Luis Angel Paredes Torrez

Entrada: ej7_boids_resultados.csv
  peso_separacion = 1.5, peso_cohesion = 1.0, radio_vision = 5, radio_separacion = 2,
  peso_alineacion en {0.0, 0.3, 0.6, 1.0, 1.5, 2.5}, 30 réplicas, 500 ticks, valores finales.
"""
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("ej7_boids_resultados.csv", skiprows=6)
print("Corridas:", df["[run number]"].nunique())

res = df.groupby("peso_alineacion").agg(
    polarizacion_media=("polarizacion", "mean"),
    polarizacion_std=("polarizacion", "std"),
    vecinos_media=("vecinos_promedio", "mean"),
    vecinos_std=("vecinos_promedio", "std"),
).round(3)
print("\nMedia y desviación estándar por peso_alineacion:")
print(res.to_string())

# ---- Gráfica 1: transición orden-desorden ----
fig, ax = plt.subplots(figsize=(7, 4.5))
ax.errorbar(res.index, res["polarizacion_media"], yerr=res["polarizacion_std"], fmt="o-",
            capsize=4, color="#b03a2e")
ax.axhline(0.85, ls="--", color="gray", label="umbral de bandada sincronizada (0.85)")
ax.set_xlabel("peso_alineacion"); ax.set_ylabel("polarización promedio (0 a 1)")
ax.set_ylim(0, 1.05); ax.set_title("Boids: transición orden-desorden")
ax.grid(alpha=0.3); ax.legend()
fig.tight_layout(); fig.savefig("ej7_grafica1_polarizacion.png", dpi=150)

# ---- Gráfica 2: agrupamiento ----
fig, ax = plt.subplots(figsize=(7, 4.5))
ax.errorbar(res.index, res["vecinos_media"], yerr=res["vecinos_std"], fmt="s-",
            capsize=4, color="#1f4e79")
ax.set_xlabel("peso_alineacion"); ax.set_ylabel("vecinos promedio (radio_vision = 5)")
ax.set_title("Boids: agrupamiento según el peso de alineación")
ax.grid(alpha=0.3)
fig.tight_layout(); fig.savefig("ej7_grafica2_vecinos.png", dpi=150)

ordenado = res[res["polarizacion_media"] > 0.85]
if len(ordenado):
    print(f"\nP1) La polarización supera 0.85 desde peso_alineacion = {ordenado.index.min()}")
else:
    print("\nP1) Ningún nivel supera 0.85 en promedio")

# ------------------------------------------------------------------------------
# RESPUESTAS
# 1. Transición de fase (orden-desorden): con peso_alineacion = 0.0 la
#    polarización es 0.14 (movimiento caótico); sube a 0.51 con 0.3 y a 0.75 con
#    0.6. Desde peso_alineacion = 1.0 la polarización supera 0.85 (0.91 ± 0.04):
#    el sistema pasa a una bandada sincronizada. La transición ocurre entre 0.6
#    y 1.0, es decir, cuando la alineación pesa aproximadamente igual que la
#    cohesión. Por encima de 1.5 la polarización se satura (~0.94).
# 2. Tensión entre reglas: con cohesión y separación activas pero sin
#    alineación (0.0), los agentes se atraen y se repelen sin coordinar su
#    rumbo. Se forman cúmulos sueltos que se arremolinan y se deshacen
#    (comportamiento tipo enjambre/milling): cada agente gira alrededor de sus
#    vecinos en vez de avanzar con ellos. En las métricas se ve como polarización
#    muy baja (0.14, el vector promedio casi se anula porque los rumbos se
#    compensan) y pocos vecinos promedio (5.1 frente a ~28 en la bandada
#    alineada), porque sin dirección común los grupos no se mantienen unidos.
# ------------------------------------------------------------------------------
