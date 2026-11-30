# -*- coding: utf-8 -*-
# =====================================================================
# VIGÍA — Analítica e IA de la empresa (Semana 12)
# Se puede ejecutar en Google Colab (cada "# %%" es una celda) o local:
#     pip install numpy pandas scikit-learn matplotlib seaborn opencv-python tensorflow
#     python vigia_ia.py
# Al terminar escribe  src/data/resultados_python.json  que la página web
# (panel "Laboratorio de IA") lee y muestra junto a los cálculos en vivo.
# =====================================================================

# %% 1. Librerías de Python para ML
import json, os, sys
import numpy as np                      # álgebra lineal, vectores, matrices
import pandas as pd                     # tablas de datos
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt         # gráficos
import seaborn as sns                   # gráficos estadísticos
from sklearn.cluster import KMeans
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split

try:
    import tensorflow as tf             # TensorFlow + Keras
    from tensorflow import keras
    TF_OK = True
except Exception as e:                  # si no está instalado, el resto sigue funcionando
    TF_OK = False
    print("TensorFlow no disponible:", e)

try:
    import cv2                          # OpenCV (visión computacional)
    CV_OK = True
except Exception as e:
    CV_OK = False
    print("OpenCV no disponible:", e)

AQUI = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else "."
DATOS = os.path.join(AQUI, "datos")
FIGS = os.path.join(AQUI, "figuras")
SALIDA = os.path.join(AQUI, "..", "src", "data", "resultados_python.json")
os.makedirs(DATOS, exist_ok=True); os.makedirs(FIGS, exist_ok=True)
os.makedirs(os.path.dirname(SALIDA), exist_ok=True)
sns.set_theme(style="whitegrid")
R = {}                                   # aquí se acumulan los resultados para la web

# %% 2. Datos de la empresa (flota de conductores monitoreados por VIGÍA)
rng = np.random.default_rng(42)
n = 80
km = rng.normal(1800, 450, n).clip(500, 3200).round()
horas = (km / rng.normal(38, 5, n).clip(25, 55)).round(1)
frenados = rng.poisson(np.clip(km / 160 + rng.normal(0, 3, n), 1, None))
excesos = rng.poisson(np.clip(km / 400 + rng.normal(0, 1.5, n), 0.2, None))
somnolencia = rng.poisson(np.clip(horas / 45 + rng.normal(0, 0.8, n), 0.1, None))
distraccion = rng.poisson(np.clip(km / 500 + rng.normal(0, 1, n), 0.1, None))
score = (100 - 1.1 * frenados - 1.6 * excesos - 2.2 * somnolencia - 1.4 * distraccion
         + rng.normal(0, 3, n)).clip(30, 100).round()
riesgo = (score < 70).astype(int)          # riesgo alto = score por debajo de 70
conductores = pd.DataFrame({
    "conductor": [f"Conductor {i+1:02d}" for i in range(n)],
    "km_mes": km.astype(int), "horas_conduccion": horas,
    "frenados_bruscos": frenados, "excesos_velocidad": excesos,
    "alertas_somnolencia": somnolencia, "alertas_distraccion": distraccion,
    "score": score.astype(int), "riesgo_alto": riesgo,
})
conductores.to_csv(os.path.join(DATOS, "conductores_flota.csv"), index=False)

meses = pd.period_range("2025-11", periods=12, freq="M").astype(str)
t = np.arange(1, 13)
alertas = (118 - 3.4 * t + rng.normal(0, 5, 12)).round().astype(int)       # la flota mejora con VIGÍA
inspecc = (20 + 1.8 * t + rng.normal(0, 2, 12)).round().astype(int)
mensual = pd.DataFrame({"mes": meses, "n_mes": t, "alertas_totales": alertas, "inspecciones": inspecc})
mensual.to_csv(os.path.join(DATOS, "alertas_mensuales.csv"), index=False)
print(conductores.describe().round(2))

# %% 3. Estadística básica (media, mediana, varianza, desviación estándar, probabilidades)
def resumen(x):
    x = np.asarray(x, float)
    return {"n": int(x.size), "media": float(x.mean()), "mediana": float(np.median(x)),
            "varianza": float(x.var(ddof=1)), "desviacion": float(x.std(ddof=1)),
            "min": float(x.min()), "max": float(x.max())}

R["estadistica"] = {c: resumen(conductores[c]) for c in
                    ["score", "km_mes", "frenados_bruscos", "excesos_velocidad",
                     "alertas_somnolencia", "alertas_distraccion"]}
p_riesgo = float(conductores.riesgo_alto.mean())
p_somn = float((conductores.alertas_somnolencia >= 1).mean())
p_riesgo_dado_somn = float(conductores[conductores.alertas_somnolencia >= 1].riesgo_alto.mean())
R["probabilidades"] = {"P(riesgo alto)": p_riesgo, "P(somnolencia>=1)": p_somn,
                       "P(riesgo alto | somnolencia>=1)": p_riesgo_dado_somn}
print(json.dumps(R["estadistica"]["score"], indent=1), R["probabilidades"])

# %% 4. NumPy: vectores, matrices, álgebra lineal y cálculo
X = conductores[["km_mes", "frenados_bruscos", "excesos_velocidad",
                 "alertas_somnolencia", "alertas_distraccion", "score"]].to_numpy(float)
Z = (X - X.mean(0)) / X.std(0, ddof=1)                      # estandarización (vectores)
cov = np.cov(Z.T)                                            # matriz de covarianza
corr = np.corrcoef(X.T)                                      # matriz de correlación
autoval, autovec = np.linalg.eigh(cov)                       # álgebra lineal: autovalores
a = np.array([3.0, 4.0, 12.0]); b = np.array([1.0, 2.0, 2.0])
R["numpy"] = {
    "variables": ["km_mes", "frenados", "excesos", "somnolencia", "distraccion", "score"],
    "correlacion": corr.round(4).tolist(),
    "autovalores": np.sort(autoval)[::-1].round(4).tolist(),
    "varianza_explicada_pc1": float(np.sort(autoval)[::-1][0] / autoval.sum()),
    "vector_a": a.tolist(), "vector_b": b.tolist(),
    "producto_punto": float(a @ b), "norma_a": float(np.linalg.norm(a)),
    "angulo_grados": float(np.degrees(np.arccos((a @ b) / (np.linalg.norm(a) * np.linalg.norm(b))))),
    "det_cov_2x2": float(np.linalg.det(cov[:2, :2])),
}
# Cálculo: derivada y descenso por gradiente de f(w)=(w-3)^2  →  mínimo en w=3
w, lr = 0.0, 0.1
for _ in range(60):
    w -= lr * 2 * (w - 3)
R["numpy"]["descenso_gradiente_w"] = float(w)

# %% 5. Regresión lineal simple (obligatorio) — y = b0 + b1·x
x = mensual.n_mes.to_numpy(float); y = mensual.alertas_totales.to_numpy(float)
A = np.column_stack([np.ones_like(x), x])
b0, b1 = np.linalg.solve(A.T @ A, A.T @ y)                   # ecuaciones normales (álgebra lineal)
pred = b0 + b1 * x
r2 = 1 - ((y - pred) ** 2).sum() / ((y - y.mean()) ** 2).sum()
sk = LinearRegression().fit(x.reshape(-1, 1), y)             # verificación con scikit-learn
R["regresion"] = {
    "x": "n_mes", "y": "alertas_totales", "b0": float(b0), "b1": float(b1), "r2": float(r2),
    "rmse": float(np.sqrt(((y - pred) ** 2).mean())),
    "sklearn_b0": float(sk.intercept_), "sklearn_b1": float(sk.coef_[0]),
    "prediccion_mes_13": float(b0 + b1 * 13), "prediccion_mes_14": float(b0 + b1 * 14),
    "serie": mensual.to_dict(orient="list"),
}
# segunda regresión simple: score según frenados bruscos
xs = conductores.frenados_bruscos.to_numpy(float); ys = conductores.score.to_numpy(float)
c1, c0 = np.polyfit(xs, ys, 1)
R["regresion_score_frenados"] = {"b0": float(c0), "b1": float(c1),
                                 "r": float(np.corrcoef(xs, ys)[0, 1])}
print(R["regresion"]["b0"], R["regresion"]["b1"], R["regresion"]["r2"], R["regresion"]["prediccion_mes_13"])

# %% 6. Segmentación de datos — aprendizaje NO supervisado (K-means)
cols = ["km_mes", "frenados_bruscos", "excesos_velocidad", "alertas_somnolencia", "alertas_distraccion"]
Zs = StandardScaler().fit_transform(conductores[cols])
inercias = [float(KMeans(k, n_init=10, random_state=42).fit(Zs).inertia_) for k in range(1, 8)]
km_model = KMeans(3, n_init=10, random_state=42).fit(Zs)
conductores["segmento_raw"] = km_model.labels_
# se ordenan los segmentos de menor a mayor riesgo (según la media de score)
orden = conductores.groupby("segmento_raw").score.mean().sort_values(ascending=False).index.tolist()
nombres = {orden[0]: "Seguros", orden[1]: "Atención", orden[2]: "Críticos"}
conductores["segmento"] = conductores.segmento_raw.map(nombres)
R["segmentacion"] = {
    "k": 3, "variables": cols, "inercias": inercias,
    "segmentos": {s: {"n": int(g.shape[0]), "score_medio": float(g.score.mean()),
                      "km_medio": float(g.km_mes.mean()),
                      "frenados_medio": float(g.frenados_bruscos.mean()),
                      "somnolencia_media": float(g.alertas_somnolencia.mean())}
                  for s, g in conductores.groupby("segmento")},
}
print(conductores.groupby("segmento").score.agg(["count", "mean"]).round(1))

# %% 7. Red neuronal a medida de la empresa (TensorFlow + Keras)
# Predice si un conductor tendrá "riesgo alto" a partir de sus indicadores.
if TF_OK:
    tf.keras.utils.set_random_seed(42)
    F = ["km_mes", "frenados_bruscos", "excesos_velocidad", "alertas_somnolencia",
         "alertas_distraccion", "horas_conduccion"]
    Xn = StandardScaler().fit_transform(conductores[F]); yn = conductores.riesgo_alto.to_numpy()
    Xtr, Xte, ytr, yte = train_test_split(Xn, yn, test_size=0.25, random_state=42, stratify=yn)
    red = keras.Sequential([
        keras.layers.Input(shape=(len(F),)),
        keras.layers.Dense(12, activation="relu"),
        keras.layers.Dense(6, activation="relu"),
        keras.layers.Dense(1, activation="sigmoid"),
    ])
    red.compile(optimizer=keras.optimizers.Adam(0.01), loss="binary_crossentropy", metrics=["accuracy"])
    hist = red.fit(Xtr, ytr, epochs=120, batch_size=16, validation_data=(Xte, yte), verbose=0)
    loss, acc = red.evaluate(Xte, yte, verbose=0)
    R["red_neuronal"] = {"framework": f"TensorFlow {tf.__version__} / Keras",
                         "arquitectura": f"{len(F)} → 12 (ReLU) → 6 (ReLU) → 1 (sigmoide)",
                         "entradas": F, "epocas": 120, "accuracy_test": float(acc), "loss_test": float(loss),
                         "accuracy_train": float(hist.history["accuracy"][-1]),
                         "parametros": int(red.count_params())}
    red.save(os.path.join(DATOS, "red_riesgo_vigia.keras"))
    print("Red neuronal  accuracy test:", round(acc, 3))
else:
    R["red_neuronal"] = None

# %% 8. OpenCV — visión computacional (imagen de ejemplo: escena de vía)
if CV_OK:
    img = np.full((360, 640, 3), (60, 60, 60), np.uint8)
    cv2.rectangle(img, (0, 0), (640, 150), (200, 170, 120), -1)                  # cielo
    cv2.fillPoly(img, [np.array([[240, 150], [400, 150], [640, 360], [0, 360]])], (70, 70, 70))
    cv2.line(img, (320, 150), (320, 360), (255, 255, 255), 4)                    # línea de carril
    cv2.rectangle(img, (270, 190), (370, 250), (30, 30, 200), -1)                # vehículo rojo
    gris = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    bordes = cv2.Canny(cv2.GaussianBlur(gris, (5, 5), 0), 60, 150)               # bordes
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    rojo = cv2.inRange(hsv, (0, 120, 70), (10, 255, 255)) | cv2.inRange(hsv, (170, 120, 70), (180, 255, 255))
    cnts, _ = cv2.findContours(rojo, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    cajas = [cv2.boundingRect(c) for c in cnts if cv2.contourArea(c) > 200]
    lineas = cv2.HoughLinesP(bordes, 1, np.pi / 180, 60, minLineLength=60, maxLineGap=10)
    R["opencv"] = {"version": cv2.__version__, "imagen": "escena sintética 640x360",
                   "pixeles_borde": int((bordes > 0).sum()),
                   "porcentaje_borde": float((bordes > 0).mean() * 100),
                   "objetos_rojos": len(cajas), "cajas": [list(map(int, c)) for c in cajas],
                   "lineas_hough": 0 if lineas is None else int(len(lineas)),
                   "pipeline": ["cvtColor→GRAY", "GaussianBlur", "Canny", "cvtColor→HSV", "inRange",
                                "findContours", "HoughLinesP"]}
    cv2.imwrite(os.path.join(FIGS, "opencv_original.png"), img)
    cv2.imwrite(os.path.join(FIGS, "opencv_bordes.png"), bordes)
    print("OpenCV:", R["opencv"]["objetos_rojos"], "objeto(s) rojo(s)")
else:
    R["opencv"] = None

# %% 9. Gráficos (Matplotlib / Seaborn)
fig, ax = plt.subplots(1, 2, figsize=(11, 4))
ax[0].scatter(x, y, color="#ef3b3b"); ax[0].plot(x, pred, color="#222")
ax[0].scatter([13], [b0 + b1 * 13], color="#27c96a", s=90, label="predicción mes 13")
ax[0].set_title("Regresión lineal: alertas por mes"); ax[0].set_xlabel("mes"); ax[0].legend()
sns.scatterplot(data=conductores, x="frenados_bruscos", y="score", hue="segmento", ax=ax[1])
ax[1].set_title("Segmentación K-means (3 grupos)")
plt.tight_layout(); plt.savefig(os.path.join(FIGS, "regresion_y_segmentos.png"), dpi=120); plt.close()
plt.figure(figsize=(6, 5))
sns.heatmap(pd.DataFrame(corr, index=R["numpy"]["variables"], columns=R["numpy"]["variables"]),
            annot=True, fmt=".2f", cmap="RdYlGn_r")
plt.title("Matriz de correlación (NumPy)"); plt.tight_layout()
plt.savefig(os.path.join(FIGS, "correlacion.png"), dpi=120); plt.close()

# %% 10. Exportar resultados para la web
conductores.drop(columns=["segmento_raw"]).to_csv(os.path.join(DATOS, "conductores_segmentados.csv"), index=False)
with open(SALIDA, "w", encoding="utf-8") as f:
    json.dump(R, f, ensure_ascii=False, indent=1)
print("Listo →", os.path.abspath(SALIDA))
