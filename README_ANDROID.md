# VIGÍA como app de Android (Capacitor) — guía completa

Esto convierte tu proyecto web en una app Android real, instalable con ícono
propio, usando **Capacitor** (gratis, código abierto, de los mismos
creadores de Ionic). No se reescribió nada de tu código: la app de celular
usa exactamente el mismo React que ya tienes.

Sigue los pasos EN ORDEN. Son varios porque es la primera vez que se
configura (después de esto, generar una nueva versión del APK toma solo 2
comandos).

---

## Paso 0 — Instalar Android Studio (una sola vez, gratis)

1. Entra a https://developer.android.com/studio y descarga Android Studio
   para Windows.
2. Instálalo con las opciones por defecto ("Standard"). Cuando te pregunte,
   acepta las licencias del Android SDK.
3. Ábrelo al menos una vez y deja que termine de descargar sus componentes
   (puede tardar 10-20 minutos la primera vez, según tu internet).

No hace falta hacer nada más adentro por ahora, solo que quede instalado.

## Paso 1 — Instalar las piezas nuevas del proyecto

En la terminal (PowerShell), parado dentro de la carpeta `vigia` del
proyecto, corre:

```
npm install
```

Esto descarga 3 paquetes nuevos que agregamos (`@capacitor/core`,
`@capacitor/cli`, `@capacitor/android`). Todo gratis, sin cuentas ni
tarjetas.

## Paso 2 — Generar la carpeta nativa de Android

```
npm run build
```

seguido de:

```
npm run cap:add-android
```

Esto crea una carpeta nueva `android/` dentro del proyecto: es un proyecto
de Android Studio completo y real, generado automáticamente a partir de tu
app web. **No la borres ni la subas a ningún lado que no sea tu PC.**

## Paso 3 — Permiso de cámara (sin micrófono)

Abre el archivo `android/app/src/main/AndroidManifest.xml` (con VS Code,
por ejemplo) y agrega esta línea justo antes de `<application`:

```xml
<uses-permission android:name="android.permission.CAMERA" />
<uses-feature android:name="android.hardware.camera" android:required="true" />
```

Ojo: **no** agregues `RECORD_AUDIO` (micrófono) — eso es a propósito, ya
que la grabación es solo video.

## Paso 4 — Que el navegador interno le dé permiso a la cámara

Este paso es importante: por defecto, el "navegador" que usa Android por
dentro (el WebView) no le pasa el permiso de cámara a la página aunque el
`AndroidManifest.xml` ya lo tenga. Hay que decírselo explícitamente.

Abre `android/app/src/main/java/com/vigia/app/MainActivity.java` y
reemplaza todo su contenido por esto:

```java
package com.vigia.app;

import android.os.Bundle;
import android.webkit.PermissionRequest;
import android.webkit.WebChromeClient;
import com.getcapacitor.BridgeActivity;

public class MainActivity extends BridgeActivity {
  @Override
  public void onCreate(Bundle savedInstanceState) {
    super.onCreate(savedInstanceState);
    // Sin esto, la cámara web (getUserMedia) se queda pidiendo permiso
    // para siempre dentro del WebView, aunque el usuario ya lo aceptó
    // a nivel de Android.
    this.bridge.getWebView().setWebChromeClient(new WebChromeClient() {
      @Override
      public void onPermissionRequest(final PermissionRequest request) {
        request.grant(request.getResources());
      }
    });
  }
}
```

## Paso 5 — Abrir el proyecto en Android Studio

```
npm run cap:open-android
```

Esto abre Android Studio con el proyecto ya cargado. La primera vez tarda
un rato "sincronizando Gradle" (una barra de progreso abajo) — espera a
que termine antes de tocar nada.

## Paso 6 — Probarla en tu celular

**Opción A — conectado por USB (para ir viendo cambios rápido):**
1. En tu celular Android: Ajustes → Acerca del teléfono → toca 7 veces
   sobre "Número de compilación" (esto activa "Opciones de desarrollador").
2. Ajustes → Opciones de desarrollador → activa "Depuración USB".
3. Conecta el celular a la PC por USB. Puede aparecer un aviso en el
   celular preguntando si confías en la PC — acepta.
4. En Android Studio, con el celular ya detectado arriba (al lado del
   botón ▶ verde), haz clic en el botón ▶ verde ("Run"). Se instala y abre
   sola en tu celular.

**Opción B — generar un APK para pasarlo directo (sin cable):**
1. En Android Studio: menú **Build → Build App Bundle(s) / APK(s) → Build
   APK(s)**.
2. Cuando termine, te sale un aviso abajo a la derecha con un enlace
   "locate" — haz clic para ver el archivo `app-debug.apk`.
3. Pásate ese archivo al celular (por USB, WhatsApp Web, Google Drive, lo
   que te resulte más fácil).
4. En el celular, al abrir ese archivo para instalarlo, Android puede
   bloquearlo por venir de "fuera de la Play Store": te va a salir un
   botón "Configuración" → activa "Permitir de esta fuente" → volvé atrás
   e instala. Esto se hace una sola vez por app.

---

## Sobre el rendimiento (por ahora, sin tocar)

Los modelos de IA (detección de objetos, rostro, OCR) van a sentirse más
pesados en un celular que en tu PC. Todavía no le bajé la resolución ni la
frecuencia de detección para no adelantarme — probemos primero cómo se
siente tal cual en tu celular, y con eso decidimos juntos qué tan agresivo
hay que bajarle para que no se caliente ni se ponga lento. Avísame qué tal
la sientes al probarla.
