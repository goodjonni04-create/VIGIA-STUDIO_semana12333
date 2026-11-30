# VIGÍA — copiloto de conducción (React + Vite)

App que ayuda al conductor a estar atento: reconoce el entorno con IA (peatones,
vehículos, semáforos, señales), vigila al conductor (somnolencia, distracción) y
avisa por pantalla, sonido y voz. Todo corre en el navegador, sin backend y sin
servicios de pago.

## Cómo correrlo

### Como página web (navegador)

```bash
npm install
npm run dev
```

Requiere internet la primera vez (descarga los modelos de IA y el lector de texto del DNI).

### Como app de escritorio (Electron) — abrir con Visual Studio Code

VIGÍA también corre como app de escritorio normal (ventana propia, ícono en la
barra de tareas, sin necesidad de abrir un navegador), usando **Electron**
(gratis, sin licencias). Es el mismo código: no se perdió ni se duplicó nada,
solo se le agregó un "envoltorio" de escritorio.

1. Abre la carpeta del proyecto en Visual Studio Code (`Archivo → Abrir carpeta…`).
2. Abre una terminal dentro de VS Code (`Terminal → Nueva terminal`) e instala
   las dependencias (solo la primera vez, o cuando cambien):
   ```bash
   npm install
   ```
3. Para probarla mientras desarrollas (abre la ventana de escritorio y se
   recarga sola con cada cambio):
   ```bash
   npm run electron:dev
   ```
4. Para generar el instalador / ejecutable final (queda en la carpeta `release/`):
   ```bash
   npm run electron:build
   ```
   - Windows → instalador `.exe` (NSIS) y una versión portable.
   - macOS → `.dmg`.
   - Linux → `.AppImage`.

   `electron-builder` genera el instalador para el sistema operativo en el
   que corres el comando (para hacer el `.exe` de Windows, corre el comando
   en Windows).

> Nota: los datos (cuentas, vehículos, clips de video, etc.) se guardan
> localmente en el dispositivo. La versión de escritorio y la versión web
> guardan sus datos por separado (son "perfiles" distintos, como dos
> navegadores distintos): las cuentas o clips que ya creaste probando en el
> navegador no aparecen solos en la app de escritorio la primera vez que la
> abras, porque cada una tiene su propio almacenamiento local.

## Cuentas y roles

- **Cliente**: crea su cuenta con correo, DNI y contraseña. Sus vehículos, agenda,
  documentos y checklists se guardan por cuenta.
- **Empleado**: se registra con el código de empleado (`src/lib/config.js`, cámbialo).
  Ve el panel **Clientes registrados** con los datos de cada cuenta.
- Los datos viven en el `localStorage` de este navegador: solo se ven las cuentas
  creadas en este equipo.

## IA usada (todo gratis)

| Función | Modelo |
|---|---|
| Objetos de la vía (peatón, auto, semáforo, PARE…) | EfficientDet-Lite2 (MediaPipe) + filtros propios: umbral por clase, supresión persona/animal y confirmación en 2 cuadros |
| Somnolencia y distracción | face-api.js: 68 puntos faciales → apertura de ojos (EAR) y giro de cabeza |
| Escáner de vehículos | EfficientDet localiza el auto → MobileNet clasifica el recorte → color estimado |
| DNI | OCR (tesseract.js) confirma que es un DNI + face-api compara el rostro del documento con el de la cámara |
| Manos | MediaPipe HandLandmarker |

## Corrección del error del escáner

`mobilenet.load({ modelUrl })` se llamaba sin `version`, y el paquete ejecuta
`version.toFixed(2)` → "Cannot read properties of undefined (reading 'toFixed')".
Ahora `src/lib/mobilenetModel.js` carga MobileNet v2 con su URL oficial y lo usan
tanto el Escáner como Inspección IA.

## Analítica e IA (Semana 12)

Sección nueva para empleados: **Indicadores de la empresa** y **Laboratorio de IA**
(estadística, regresión lineal, segmentación K-means, red neuronal, OpenCV, NumPy).
Los scripts de Python están en `python/` (también como cuaderno de Colab).
Detalle y guion de exposición en `ENTREGA_SEMANA12.md`.
