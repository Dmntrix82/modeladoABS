"""
TP3 - Ejercicio 1: Segregación espacial (Modelo de Schelling)
Análisis de los resultados de BehaviorSpace con pandas y matplotlib.
Autor: Luis Angel Paredes Torrez

Archivo de entrada: ej1_schelling_resultados.csv (formato Table de BehaviorSpace)
Experimento: umbral_similitud de 10 a 80 (paso 10), 30 réplicas por nivel,
parada cuando %_felices = 100 o a los 500 ticks.
"""
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("ej1_schelling_resultados.csv", skiprows=6)
# Con runMetricsEveryStep desactivado, cada fila es el estado final de una corrida
print("Corridas:", df["[run number]"].nunique())

resumen = df.groupby("umbral_similitud").agg(
    similitud_media=("%_similitud_real", "mean"),
    similitud_std=("%_similitud_real", "std"),
    ticks_media=("ticks", "mean"),
    ticks_std=("ticks", "std"),
    felices_media=("%_felices", "mean"),
).round(2)
print("\nMedia y desviación estándar por umbral (30 réplicas):")
print(resumen.to_string())

# ---- Gráfica 1: umbral vs similitud real con barras de error y recta y = x ----
fig, ax = plt.subplots(figsize=(7, 4.5))
ax.errorbar(resumen.index, resumen["similitud_media"], yerr=resumen["similitud_std"],
            fmt="o-", capsize=4, color="#1f4e79", label="% similitud real (media ± DE)")
ax.plot([0, 100], [0, 100], "--", color="gray", label="referencia y = x")
ax.set_xlabel("umbral_similitud (%)")
ax.set_ylabel("% similitud real promedio")
ax.set_xlim(0, 90); ax.set_ylim(0, 105)
ax.set_title("Schelling: tolerancia individual vs segregación real")
ax.grid(alpha=0.3); ax.legend()
fig.tight_layout(); fig.savefig("ej1_grafica1_similitud.png", dpi=150)

# ---- Gráfica 2: umbral vs ticks de convergencia ----
fig, ax = plt.subplots(figsize=(7, 4.5))
ax.errorbar(resumen.index, resumen["ticks_media"], yerr=resumen["ticks_std"],
            fmt="s-", capsize=4, color="#b03a2e")
ax.axhline(500, ls=":", color="gray", label="límite de 500 ticks")
ax.set_xlabel("umbral_similitud (%)")
ax.set_ylabel("ticks promedio de convergencia")
ax.set_title("Schelling: tiempo de convergencia")
ax.grid(alpha=0.3); ax.legend()
fig.tight_layout(); fig.savefig("ej1_grafica2_ticks.png", dpi=150)

u30 = resumen.loc[30]
print(f"\nP1) Con umbral 30%: similitud real promedio = {u30['similitud_media']:.1f}% "
      f"(DE {u30['similitud_std']:.1f}).")
colapso = resumen[resumen["felices_media"] < 100].index.min()
print(f"P2) El sistema colapsa (no converge en 500 ticks) con umbral = {colapso}%.")

# ------------------------------------------------------------------------------
# RESPUESTAS
# 1. Con un umbral del 30% la similitud real alcanzada es ~73.9% en promedio
#    (DE ~2.2). Es más del doble de la tolerancia individual porque cada mudanza
#    modifica el vecindario de origen y de destino: al irse un agente, los que
#    quedan pierden un vecino parecido y pueden volverse insatisfechos, lo que
#    genera una cascada de mudanzas. El sistema solo se detiene cuando TODOS
#    están satisfechos, y los estados estables que el azar encuentra primero son
#    los de grupos homogéneos (clusters). Así, preferencias suaves a nivel
#    individual producen segregación fuerte a nivel macro (fenómeno emergente).
# 2. Hasta 70% el modelo converge (aunque cada vez más lento: 10 ticks con 30%,
#    30 ticks con 60% y 56 ticks con 70%). Con umbral = 80% el sistema colapsa:
#    ninguna de las 30 réplicas converge en 500 ticks, solo ~12% de los agentes
#    queda feliz y la similitud real cae a ~52% (casi la del reparto al azar),
#    porque los agentes se mudan sin parar y no logran formar grupos estables.
# ------------------------------------------------------------------------------
