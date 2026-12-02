"""
TP3 - Ejercicio 4: Inteligencia de enjambre y forrajeo de hormigas (estigmergia)
Análisis de BehaviorSpace con pandas y matplotlib.
Autor: Luis Angel Paredes Torrez

Entrada: ej4_hormigas_resultados.csv
  num_hormigas = 100, tasa_evaporacion en {0.01, 0.05, 0.10, 0.20, 0.35, 0.50},
  30 réplicas por nivel, 1000 ticks, valores finales.
"""
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("ej4_hormigas_resultados.csv", skiprows=6)
df["porcentaje_B"] = 100 - df["porcentaje_A"]
print("Corridas:", df["[run number]"].nunique())

res = df.groupby("tasa_evaporacion").agg(
    comida_media=("comida_recolectada", "mean"),
    comida_std=("comida_recolectada", "std"),
    pctA_media=("porcentaje_A", "mean"),
    pctA_std=("porcentaje_A", "std"),
    pctB_media=("porcentaje_B", "mean"),
).round(2)
print("\nMedia y desviación estándar por tasa de evaporación:")
print(res.to_string())

# ---- Gráfica 1: evaporación vs comida recolectada ----
fig, ax = plt.subplots(figsize=(7, 4.5))
ax.errorbar(res.index, res["comida_media"], yerr=res["comida_std"], fmt="o-", capsize=4,
            color="#1f4e79")
ax.set_xlabel("tasa_evaporacion"); ax.set_ylabel("comida recolectada promedio (1000 ticks)")
ax.set_title("Forrajeo: evaporación vs recolección")
ax.grid(alpha=0.3)
fig.tight_layout(); fig.savefig("ej4_grafica1_comida.png", dpi=150)

# ---- Gráfica 2: % explotación Fuente A vs Fuente B ----
fig, ax = plt.subplots(figsize=(7, 4.5))
x = range(len(res))
ax.bar([i - 0.2 for i in x], res["pctA_media"], width=0.4, yerr=res["pctA_std"], capsize=3,
       color="#5dade2", label="Fuente A (cercana)")
ax.bar([i + 0.2 for i in x], res["pctB_media"], width=0.4, color="#1f4e79", label="Fuente B (lejana)")
ax.axhline(50, ls="--", color="gray", lw=1)
ax.set_xticks(list(x)); ax.set_xticklabels([str(v) for v in res.index])
ax.set_xlabel("tasa_evaporacion"); ax.set_ylabel("% de viajes")
ax.set_title("Explotación de la Fuente A vs la Fuente B")
ax.legend(); ax.grid(alpha=0.3, axis="y")
fig.tight_layout(); fig.savefig("ej4_grafica2_fuentes.png", dpi=150)

optima = res["comida_media"].idxmax()
print(f"\nP1) Tasa de evaporación óptima: {optima} "
      f"({res.loc[optima, 'comida_media']:.0f} unidades en promedio).")

# ------------------------------------------------------------------------------
# RESPUESTAS
# 1. Evaporación óptima: 0.05 maximiza la recolección (~839 unidades). Con 0.01
#    la feromona casi no desaparece: se acumulan rastros viejos y amplios
#    (incluso a la fuente lejana) y las hormigas no distinguen el mejor camino,
#    así que la colonia reparte su esfuerzo casi 50/50 entre A y B (56% en A) y
#    recolecta menos. Con 0.50 la feromona se borra en pocos ticks: el rastro no
#    alcanza a sostenerse, las hormigas exploran casi al azar y la recolección
#    cae a ~290 unidades (un tercio del óptimo). El valor intermedio equilibra
#    memoria (seguir el rastro) y olvido (abandonar caminos malos).
# 2. Emergencia del camino más corto: ninguna hormiga conoce las coordenadas de
#    las fuentes, pero la Fuente A está más cerca, así que las hormigas que la
#    encuentran regresan antes y refuerzan su rastro más veces por unidad de
#    tiempo. Como la feromona se evapora a la misma tasa en todo el mapa, el
#    rastro corto se mantiene más concentrado y atrae a más exploradoras, que a
#    su vez lo refuerzan (retroalimentación positiva). Por eso, con evaporación
#    moderada (0.10-0.20), entre el 66% y el 78% de los viajes van a la Fuente A.
# ------------------------------------------------------------------------------
