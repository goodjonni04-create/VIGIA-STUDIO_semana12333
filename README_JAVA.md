# Recomendaciones IA (árbol de decisión) – VIGIA

Panel nuevo para **empleados**: menú *Analítica e IA → Recomendaciones IA (árbol)*.
Elige un cliente registrado (o de la flota simulada) y verás sus recomendaciones, el árbol de decisión
con su ruta resaltada, el catálogo recursivo, correlaciones, validación cruzada, comparación con el sistema
actual, encuesta de satisfacción, costos e infraestructura y casos de éxito.

El cálculo corre en **Java** (carpeta `java/`, sin librerías externas). React solo lo consulta por `/api/*`.

## Requisitos
- Node 18+ (ya lo usas) y **JDK 17 o superior** (`javac -version` debe funcionar).

## Usar en tu computador (desarrollo)
```
npm install
npm run dev:all
```
Abre la dirección que muestre Vite (normalmente http://localhost:5173), inicia sesión como **empleado** y entra a
*Recomendaciones IA*. La primera vez Java tarda unos segundos en entrenar y validar los modelos.
(`npm run dev` sigue funcionando como siempre, pero ese panel necesita Java: usa `dev:all`.)

## Todo en un solo servidor Java (hosting)
```
npm install
npm start          # compila React (dist/) y lo sirve junto con la API en http://localhost:8080
```
En un servidor define una clave para la API: `EMPLEADO_USER` y `EMPLEADO_PASS` (sin ellas Java solo escucha en
localhost y no pide clave). Puerto: variable `PORT`. Hay también variables `WEB_DIR` (por defecto `dist`).

## API (Java)
`GET /api/base` · `/api/cliente?id=&depth=&accion=` · `/api/cv?depth=` · `/api/costos?n=` · `GET/POST /api/encuesta`
