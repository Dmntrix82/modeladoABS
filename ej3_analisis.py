"""
TP3 - Ejercicio 3: Propagación de incendio forestal (teoría de percolación)
Análisis complementario del barrido de BehaviorSpace para encontrar el umbral crítico.
Autor: Luis Angel Paredes Torrez

Entrada: ej3_incendio_resultados.csv
  probabilidad_propagacion de 30% a 80% (paso 5%), 20 réplicas, foco en la columna izquierda.
"""
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("ej3_incendio_resultados.csv", skiprows=6)
df["cruzo"] = df["cruzo?"].astype(str).str.lower() == "true"

res = df.groupby("probabilidad_propagacion").agg(
    quemado_media=("porcentaje_quemado", "mean"),
    quemado_std=("porcentaje_quemado", "std"),
    prob_cruzar=("cruzo", "mean"),
    ticks_media=("ticks", "mean"),
).round(2)
res["prob_cruzar"] = (res["prob_cruzar"] * 100).round(0)
print(res.to_string())

fig, ax1 = plt.subplots(figsize=(7, 4.5))
ax1.errorbar(res.index, res["quemado_media"], yerr=res["quemado_std"], fmt="o-", capsize=4,
             color="#b03a2e", label="% del bosque quemado (media ± DE)")
ax1.bar(res.index, res["prob_cruzar"], width=3, alpha=0.25, color="gray",
        label="% de réplicas que cruzan el bosque")
ax1.axvline(50, ls="--", color="black", lw=1)
ax1.text(50.5, 5, "umbral teórico ~50%", fontsize=8)
ax1.set_xlabel("probabilidad_propagacion (%)"); ax1.set_ylabel("%")
ax1.set_title("Incendio forestal: transición de percolación")
ax1.grid(alpha=0.3); ax1.legend(fontsize=8, loc="center left")
fig.tight_layout(); fig.savefig("ej3_grafica_umbral.png", dpi=150)

critico = res[res["prob_cruzar"] == 100].index.min()
casi_todo = res[res["quemado_media"] >= 90].index.min()
print(f"\nEl fuego cruza siempre el bosque desde p = {critico}%;"
      f" quema más del 90% del bosque desde p = {casi_todo}%.")

# ------------------------------------------------------------------------------
# RESPUESTAS
# 1. Umbral crítico: por debajo de 45% el fuego se apaga cerca del foco (quema
#    menos del 8% del bosque y nunca cruza). En 50% el comportamiento es
#    indeciso: el fuego cruza en el 60% de las réplicas y la dispersión es enorme
#    (44.8% ± 19.1%). Desde 55% cruza siempre (87% quemado) y desde 60% quema
#    más del 90% del bosque. El umbral crítico está entre 50% y 55%, que coincide
#    con el umbral teórico de percolación de enlaces en una red cuadrada (50%).
# 2. Cortafuegos: serían patches que nunca pueden ser rojos (en el modelo, el
#    interruptor cortafuegos? crea dos columnas cafés). Cortan los caminos de
#    propagación: si la franja es continua, el fuego no puede pasar al otro lado
#    sin importar la probabilidad (con 70% solo se quemó el 32.9% del bosque, la
#    parte antes del primer cortafuego). Si tuvieran huecos, el fuego solo podría
#    cruzar por ellos, lo que equivale a bajar la conectividad del bosque y subir
#    el umbral crítico efectivo.
# ------------------------------------------------------------------------------
