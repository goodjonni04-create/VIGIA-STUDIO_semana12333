# VIGÍA — Entrega Semana 12 (exposición lunes 02 de noviembre)

Todo lo anterior del proyecto (Escáner, DNI, cámara, grabaciones, roles, etc.) sigue igual.
Lo nuevo se agregó en una sección aparte: **Analítica e IA** (solo cuenta *Empleado*, que es el lado "empresa") y en **Score del conductor** (cuenta *Cliente*).

## Dónde está cada requisito

| # | Requisito del profesor | Dónde verlo en la web | Código |
|---|---|---|---|
| 1 | Añadir regresión lineal | Empleado → Analítica e IA → Laboratorio de IA → **Regresión lineal** | `src/lib/ia/regresion.js`, `src/components/ia/TabRegresion.jsx` |
| 2 | Regresión lineal simple | Misma pestaña (y = b0 + b1·x, R², RMSE, predicción) | idem |
| 3 | Estadística básica: media, mediana, varianza, desviación, probabilidades | Laboratorio → **Estadística** | `src/lib/ia/estadistica.js`, `TabEstadistica.jsx` |
| 4 | Librerías Python ML: NumPy, Pandas, TensorFlow/Keras, Matplotlib/Seaborn, álgebra lineal, cálculo, matrices, vectores | Python: `python/vigia_ia.py` y `python/VIGIA_IA_Colab.ipynb`. Web: Laboratorio → **NumPy / Matrices** | `src/lib/ia/numpy.js`, `TabNumpy.jsx` |
| 5 | OpenCV para visión computacional | Python: sección 8 de `vigia_ia.py`. Web: Laboratorio → **Visión (OpenCV)** (subes una foto y ves los bordes) | `src/lib/ia/vision.js`, `TabVision.jsx` |
| 6 | Segmentación de datos (aprendizaje no supervisado) | Laboratorio → **Segmentación** (K-means, método del codo) | `src/lib/ia/kmeans.js`, `TabSegmentacion.jsx` |
| 7 | Red neuronal personalizada a la empresa | Laboratorio → **Red neuronal** (se entrena en el navegador con TensorFlow.js; probador de conductores) | `src/lib/ia/redNeuronal.js`, `TabRed.jsx` |

### Indicadores a nivel web aplicados a la empresa
Empleado → Analítica e IA → **Indicadores de la empresa** (`IndicadoresEmpresa.jsx`):
1. Segmentación aplicada a la empresa → tarjeta "Segmentación de la flota".
2. Regresión lineal aplicada → tarjeta "Predicción por regresión lineal" (alertas previstas del próximo mes como indicador).
3. Estadística básica / media aritmética → tarjetas superiores (score medio, mediana, desviación, probabilidad de riesgo).
4. NumPy en web aplicado → tarjeta "Matriz de correlación" y autovalores.

### Predicción como indicador (Colab + web)
- Colab/Python calcula la regresión y exporta `src/data/resultados_python.json`.
- La web la muestra como indicador en **Indicadores de la empresa** y, para el cliente, en **Score del conductor → Predicción de tu score**.
- En cada pestaña se compara el cálculo en vivo (JS) con el de Python: coinciden.

## OneDrive (checklist)
- [ ] Subir TODA la fuente del proyecto (sin `node_modules` ni `dist`).
- [ ] Video de 5 minutos mostrando que funciona (guion abajo).
- [ ] Segmentación de datos: `python/vigia_ia.py` (sección 6), `python/datos/conductores_segmentados.csv`, `python/figuras/regresion_y_segmentos.png`.

## Guion del video (5 min)
1. 0:00 Login como Empleado → Indicadores de la empresa (media, desviación, predicción).
2. 1:00 Laboratorio → Estadística → Regresión (cambiar mes, ver predicción).
3. 2:00 Segmentación (cambiar k, método del codo).
4. 3:00 Red neuronal: Entrenar y probar un conductor.
5. 3:45 Visión: subir una foto → bordes. NumPy: matriz de correlación.
6. 4:15 Mostrar el Colab ejecutado + login como Cliente → Score con predicción.

## Notas honestas
- La flota (80 conductores) y los 12 meses son un **dataset de ejemplo** generado con Python (semilla fija). Lo real de la app (evaluaciones, inspecciones, accesos) se suma en las tarjetas de "Datos reales".
- La red neuronal tiene pocos datos: ~85 % en prueba y sobreajuste leve.
- Para correr Python: `pip install -r python/requirements.txt` y `python python/vigia_ia.py`, o abre el `.ipynb` en Colab.
