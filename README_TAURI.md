# VIGÍA con Tauri — versión de escritorio "liviana" (opcional)

Esto agrega una **segunda** forma de tener VIGÍA como app de escritorio,
más liviana que Electron (instalador de pocos MB en vez de ~150 MB, y usa
mucha menos memoria). **No borra ni reemplaza tu versión de Electron** —
las dos van a convivir en el mismo proyecto; usas la que prefieras.

Como Tauri usa Rust por dentro (en vez de más JavaScript), hay una
instalación extra la primera vez. Después de eso, es tan simple como
Electron.

---

## Paso 0 — Instalar las herramientas de Rust (una sola vez, gratis)

### 0.1 — Herramientas de compilación de Windows
Rust necesita el mismo compilador de C++ que usa Windows por dentro:
1. Entra a https://visualstudio.microsoft.com/visual-cpp-build-tools/
2. Descarga e instala "Build Tools for Visual Studio".
3. En el instalador, marca la casilla **"Desarrollo para el escritorio con
   C++"** y dale a Instalar. (Pesa unos GB, como Android Studio — es
   normal, tómate un café mientras baja.)

### 0.2 — Rust
1. Entra a https://rustup.rs
2. Descarga `rustup-init.exe` y ejecútalo.
3. Cuando te pregunte, escribe `1` y Enter (instalación por defecto).
4. **Cierra y vuelve a abrir VS Code por completo** después de esto (para
   que la terminal detecte que Rust ya está instalado).

### 0.3 — Confirmá que quedó instalado
En una terminal PowerShell nueva, corre:

```
rustc --version
```

Debería mostrarte algo como `rustc 1.8x.x`. Si te dice que no reconoce el
comando, cierra VS Code del todo (no solo la ventana) y ábrelo de nuevo.

---

## Paso 1 — Instalar la pieza nueva del proyecto

Parado dentro de la carpeta `vigia`, corre:

```
npm install
```

(Esto trae `@tauri-apps/cli`, que ya agregamos al proyecto — gratis, sin
cuentas.)

## Paso 2 — Generar el proyecto nativo de Tauri

Corre:

```
npx tauri init
```

Te va a hacer varias preguntas, una por una. Respóndelas **exactamente**
así (escribe la respuesta y Enter en cada una; para las que ya viene un
valor entre corchetes `[algo]`, si coincide con lo de abajo simplemente
presiona Enter para aceptarlo):

| Pregunta (más o menos así) | Qué responder |
|---|---|
| What is your app name? | `VIGIA` |
| What should the window title be? | `VIGÍA` |
| Where are your web assets located...? | `../dist` |
| What is the url of your dev server? | `http://localhost:5173` |
| What is your frontend dev command? | `npm run dev` |
| What is your frontend build command? | `npm run build` |

Esto crea una carpeta nueva `src-tauri/` con todo el proyecto de Rust
generado automáticamente. **No la toques a mano** salvo que yo te lo pida.

## Paso 3 — Probarla

```
npm run tauri:dev
```

La primera vez va a **compilar Rust**, así que tarda varios minutos (verás
mucho texto pasando, es normal). Al terminar, se abre una ventana propia
de VIGÍA — mucho más liviana que la de Electron, pero con la misma app
adentro.

## Paso 4 — Generar el instalador final

```
npm run tauri:build
```

Al terminar, el instalador queda dentro de
`src-tauri/target/release/bundle/` (una carpeta `nsis/` con el `.exe`
instalador, similar a lo que ya tenías con Electron en `release/`).

---

## Notas

- La cámara funciona igual que en Electron: Windows te va a preguntar el
  permiso de cámara la primera vez que la app la use, normal del sistema.
- Si en el Paso 2 alguna pregunta no aparece exactamente igual (Tauri
  cambia de vez en cuando el orden o el texto), no pasa nada: contéstala
  con el valor de la tabla que más se le parezca, o pégame una captura y
  te digo qué poner.
- Este es un agregado nuevo y opcional. Tu app de Electron (`npm run
  electron:dev` / `npm run electron:build`) sigue funcionando exactamente
  igual que antes, sin ningún cambio.
