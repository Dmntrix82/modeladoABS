"""
TP3 - Ejercicio 2: Flujo de tráfico y atascos fantasma (Nagel-Schreckenberg)
Análisis de BehaviorSpace con pandas y matplotlib - Diagrama Fundamental del Tráfico
Autor: Luis Angel Paredes Torrez

Entradas:
  ej2_trafico_resultados.csv        -> num_coches 10..90 (paso 10), p_frenado 0.0 y 0.3,
                                       30 réplicas, 300 ticks, velocidad_maxima = 5
  ej2_densidad_fina_resultados.csv  -> barrido fino num_coches 5..35 (paso 1), 10 réplicas,
                                       para ubicar con precisión la densidad de flujo máximo
Se usan las métricas promediadas en los ticks 101-300 (se descartan 100 ticks de
calentamiento): velocidad_estable y flujo_estable.
"""
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("ej2_trafico_resultados.csv", skiprows=6)
df["densidad"] = df["num_coches"] / 100
print("Corridas:", df["[run number]"].nunique())

res = df.groupby(["p_frenado", "densidad"]).agg(
    vel_media=("velocidad_estable", "mean"), vel_std=("velocidad_estable", "std"),
    flujo_media=("flujo_estable", "mean"), flujo_std=("flujo_estable", "std"),
).round(4)
print("\nMedia y desviación estándar por p_frenado y densidad:")
print(res.to_string())

colores = {0.0: "#1f4e79", 0.3: "#b03a2e"}
etiqueta = {0.0: "p_frenado = 0.0 (ideal)", 0.3: "p_frenado = 0.3 (real)"}

# ---- Gráfica 1: densidad vs velocidad promedio ----
fig, ax = plt.subplots(figsize=(7, 4.5))
for p, g in res.groupby(level=0):
    g = g.droplevel(0)
    ax.errorbar(g.index, g["vel_media"], yerr=g["vel_std"], fmt="o-", capsize=4,
                color=colores[p], label=etiqueta[p])
ax.set_xlabel("densidad (coches / celda)"); ax.set_ylabel("velocidad promedio (celdas/tick)")
ax.set_title("Diagrama fundamental: densidad vs velocidad")
ax.grid(alpha=0.3); ax.legend()
fig.tight_layout(); fig.savefig("ej2_grafica1_velocidad.png", dpi=150)

# ---- Gráfica 2: densidad vs flujo vehicular ----
fino = pd.read_csv("ej2_densidad_fina_resultados.csv", skiprows=6)
fino["densidad"] = fino["num_coches"] / 100
rf = fino.groupby(["p_frenado", "densidad"]).agg(
    flujo_media=("flujo_estable", "mean"), flujo_std=("flujo_estable", "std"))

fig, ax = plt.subplots(figsize=(7, 4.5))
for p, g in res.groupby(level=0):
    g = g.droplevel(0)
    ax.errorbar(g.index, g["flujo_media"], yerr=g["flujo_std"], fmt="o-", capsize=4,
                color=colores[p], label=etiqueta[p] + " (30 réplicas)")
for p, g in rf.groupby(level=0):
    g = g.droplevel(0)
    ax.plot(g.index, g["flujo_media"], ":", color=colores[p], alpha=0.8,
            label=etiqueta[p] + " (barrido fino)")
ax.set_xlabel("densidad (coches / celda)"); ax.set_ylabel("flujo vehicular promedio")
ax.set_title("Diagrama fundamental: densidad vs flujo")
ax.grid(alpha=0.3); ax.legend(fontsize=8)
fig.tight_layout(); fig.savefig("ej2_grafica2_flujo.png", dpi=150)

print("\nP1) Densidad de flujo máximo:")
for p, g in res.groupby(level=0):
    g = g.droplevel(0)
    print(f"  p={p}: barrido grueso -> densidad {g['flujo_media'].idxmax():.2f}, "
          f"flujo máx {g['flujo_media'].max():.3f}")
for p, g in rf.groupby(level=0):
    g = g.droplevel(0)
    print(f"  p={p}: barrido fino   -> densidad {g['flujo_media'].idxmax():.2f}, "
          f"flujo máx {g['flujo_media'].max():.3f}")

print("\nP2) Variabilidad entre réplicas (desviación estándar media del flujo):")
print(res.groupby(level=0)["flujo_std"].mean().round(4).to_string())

# ------------------------------------------------------------------------------
# RESPUESTAS (ver los valores exactos impresos arriba)
# 1. Capacidad crítica: con conductores ideales (p = 0.0) el flujo crece en línea
#    recta (flujo = 5 x densidad) hasta la densidad crítica 0.17 (17 coches en
#    100 celdas, que coincide con la teoría 1/(vmax+1)), donde alcanza su máximo
#    (0.83). Con p = 0.3 el máximo llega antes, en densidad 0.12, con un flujo
#    mucho menor (0.53). Pasada esa densidad, cualquier frenado se propaga hacia atrás y
#    aparece el atasco fantasma: la rama derecha del diagrama es la de congestión.
# 2. Impacto humano: el frenado aleatorio reduce la capacidad máxima de la vía en
#    ~36% y adelanta el colapso a densidades más bajas. Además, con p = 0.0 el
#    sistema es determinista una vez estabilizado (desviación estándar 0 entre
#    réplicas), mientras que con p = 0.3 aparecen atascos espontáneos que
#    nacen y se disuelven al azar, por lo que hay dispersión entre réplicas,
#    máxima cerca de la densidad crítica.
# ------------------------------------------------------------------------------
