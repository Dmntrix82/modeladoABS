"""
TP3 - Ejercicio 5: Difusión de una innovación tecnológica (protocolo ODD)
Curvas de adopción obtenidas con BehaviorSpace (registro en cada tick).
Autor: Luis Angel Paredes Torrez

Entrada: ej5_innovacion_resultados.csv
  umbral-influencia en {0.1, 0.2, 0.3, 0.4, 0.5}, probabilidad-publicidad = 0.01,
  10 réplicas por nivel, hasta 150 ticks (el modelo se detiene cuando todos adoptan).
"""
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("ej5_innovacion_resultados.csv", skiprows=6)
df = df.rename(columns={"[run number]": "run", "[step]": "tick"})

# Las corridas que terminan antes de 150 ticks se completan con su último valor (100%)
curvas = (df.pivot_table(index="tick", columns="run", values="porcentaje_adoptantes")
            .reindex(range(0, 151)).ffill())
umbral_de = df.groupby("run")["umbral-influencia"].first()

fig, ax = plt.subplots(figsize=(7, 4.5))
for u, color in zip(sorted(umbral_de.unique()), ["#1b9e77", "#66a61e", "#e6ab02", "#d95f02", "#7570b3"]):
    runs = umbral_de[umbral_de == u].index
    media = curvas[runs].mean(axis=1)
    ax.plot(media.index, media.values, color=color, label=f"umbral = {u}")
ax.set_xlabel("ticks"); ax.set_ylabel("% de adoptantes (promedio de 10 réplicas)")
ax.set_title("Curvas de adopción de la innovación")
ax.set_xlim(0, 80); ax.grid(alpha=0.3); ax.legend()
fig.tight_layout(); fig.savefig("ej5_curvas_adopcion.png", dpi=150)

# tiempo hasta 50% y 90% de adopción
def primer_tick(col, nivel):
    s = curvas[col]
    return s[s >= nivel].index.min()

tabla = pd.DataFrame({
    "umbral": umbral_de,
    "t_50": [primer_tick(r, 50) for r in umbral_de.index],
    "t_90": [primer_tick(r, 90) for r in umbral_de.index],
}).groupby("umbral").mean().round(1)
print("Ticks promedio para alcanzar el 50% y el 90% de adopción:")
print(tabla.to_string())

# ------------------------------------------------------------------------------
# CONCLUSIÓN
# - Con umbral bajo (0.1-0.2) la influencia social domina: basta un vecino
#   adoptante para convencer a otro, y el 50% se alcanza en ~2 ticks. La curva
#   sube casi vertical y luego queda una cola larga: las personas aisladas (sin
#   vecinos en radio 3) solo adoptan por publicidad (1% por tick).
# - Con umbral medio (0.3-0.5) aparece la curva en "S": al inicio solo adoptan
#   los innovadores y quienes ven publicidad (fase lenta); cuando un grupo local
#   supera el umbral se dispara una cascada de contagio (aceleración) y al final
#   quedan pocos sin adoptar (saturación).
# - A mayor umbral, más tarda la fase inicial (t_50 pasa de ~2 a ~20 ticks):
#   la publicidad es la que "enciende" la difusión y la red social la acelera.
# ------------------------------------------------------------------------------
