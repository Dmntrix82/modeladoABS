"""
TP3 - Ejercicio 6: La tragedia de los comunes (pesca sostenible, protocolo ODD)
Análisis complementario con BehaviorSpace (registro en cada tick).
Autor: Luis Angel Paredes Torrez

Entrada: ej6_pesca_resultados.csv
  50 pescadores, tasa-regeneracion = 0.1, capacidad-carga = 100, mar de 17 x 17 patches,
  cantidad-pesca en {2, 4, ..., 20}, 5 réplicas, 500 ticks.
"""
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("ej6_pesca_resultados.csv", skiprows=6)
df = df.rename(columns={"[run number]": "run", "[step]": "tick"})

# ---- Series de tiempo de la biomasa (promedio de réplicas) ----
serie = df.groupby(["cantidad-pesca", "tick"])["biomasa_pct"].mean().unstack(0)
fig, ax = plt.subplots(figsize=(7, 4.5))
for c in serie.columns:
    ax.plot(serie.index, serie[c], label=f"pesca = {c}")
ax.set_xlabel("ticks"); ax.set_ylabel("biomasa restante (% de la inicial)")
ax.set_title("Tragedia de los comunes: evolución de la biomasa")
ax.grid(alpha=0.3); ax.legend(fontsize=7, ncol=2)
fig.tight_layout(); fig.savefig("ej6_grafica1_biomasa.png", dpi=150)

# ---- Estado final y captura de largo plazo ----
final = df[df["tick"] == df["tick"].max()]
tramo = df[df["tick"] > 400]          # captura promedio en los últimos 100 ticks
res = pd.DataFrame({
    "biomasa_final_%": final.groupby("cantidad-pesca")["biomasa_pct"].mean(),
    "captura_final_por_tick": tramo.groupby("cantidad-pesca")["captura_tick"].mean(),
    "riqueza_promedio_final": final.groupby("cantidad-pesca")["riqueza_promedio"].mean(),
}).round(2)
print(res.to_string())

fig, ax1 = plt.subplots(figsize=(7, 4.5))
ax1.plot(res.index, res["biomasa_final_%"], "o-", color="#1f4e79", label="biomasa final (%)")
ax1.set_xlabel("cantidad-pesca por pescador"); ax1.set_ylabel("biomasa final (%)", color="#1f4e79")
ax2 = ax1.twinx()
ax2.plot(res.index, res["captura_final_por_tick"], "s--", color="#b03a2e", label="captura sostenida")
ax2.set_ylabel("captura por tick (ticks 401-500)", color="#b03a2e")
ax1.set_title("Presión pesquera vs biomasa y captura sostenible")
ax1.grid(alpha=0.3)
fig.tight_layout(); fig.savefig("ej6_grafica2_presion.png", dpi=150)

# ------------------------------------------------------------------------------
# CONCLUSIÓN
# - Con extracción baja (2 a 10 por pescador) la biomasa se estabiliza entre
#   80% y 95% y la captura es sostenible en el tiempo.
# - Con 12 la biomasa baja al ~41% pero todavía se sostiene: es la extracción
#   máxima sostenible y la que deja más riqueza (6100 por pescador).
# - Desde 14 la extracción total (50 x 14 = 700 por tick) supera la capacidad
#   de regeneración del mar y la biomasa COLAPSA a 0 antes del tick 500: la
#   captura cae a 0 y los pescadores terminan con mucha menos riqueza (2198 con
#   14 y 1115 con 20) que si hubieran pescado menos. Esa es la tragedia de los
#   comunes: cada pescador maximiza su ganancia inmediata (comportamiento
#   codicioso), pero el resultado colectivo es la destrucción del recurso.
# - El redondeo de la regeneración refuerza el colapso: un patch con menos de
#   ~5 de biomasa genera un crecimiento menor que 0.5, que se redondea a 0, y ya
#   no se recupera.
# ------------------------------------------------------------------------------
