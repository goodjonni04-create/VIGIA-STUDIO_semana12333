# Verificación en dos pasos por correo — cómo activar el envío real

VIGÍA no tiene servidor propio (todo vive en tu dispositivo), así que para
mandar un correo real desde el navegador usamos **EmailJS**
(https://www.emailjs.com): tiene un plan gratuito de 200 correos al mes,
sin tarjeta de crédito ni suscripción.

**Si no haces nada de esto, la app funciona igual.** Cuando un cliente
activa "verificación en dos pasos", en vez de llegar el correo, el código
aparece en pantalla dentro de un aviso amarillo que dice "Modo de prueba".
Así puedes probar todo el flujo sin crear ninguna cuenta.

Si quieres que el correo llegue de verdad, sigue estos pasos (una sola vez):

## Paso 1 — Crear la cuenta gratis
1. Entra a https://www.emailjs.com y crea una cuenta (con tu correo o Google).
2. Confirma tu correo si te lo pide.

## Paso 2 — Conectar tu correo de envío
1. Dentro de EmailJS, ve a **"Email Services" → "Add New Service"**.
2. Elige tu proveedor (por ejemplo Gmail) y sigue los pasos para
   autorizarlo.
3. Copia el **Service ID** que te genera (algo como `service_abc1234`).

## Paso 3 — Crear la plantilla del correo
1. Ve a **"Email Templates" → "Create New Template"**.
2. En el asunto pon algo como: `Tu código de verificación VIGÍA`.
3. En el cuerpo del mensaje escribe algo como:
   ```
   Hola {{to_name}},

   Tu código de verificación de VIGÍA es: {{codigo}}

   Vence en 5 minutos. Si no fuiste tú, ignora este correo.
   ```
4. En el campo "To Email" de la plantilla, pon `{{to_email}}`.
5. Guarda y copia el **Template ID** (algo como `template_xyz789`).

## Paso 4 — Tu clave pública
1. Ve a **"Account" → "General"**.
2. Copia tu **Public Key** (no es secreta, es la que usan las apps web).

## Paso 5 — Pegarlo en el proyecto
Abre el archivo `src/lib/config.js` y reemplaza estas tres líneas con tus
datos (entre comillas, tal como los copiaste):

```js
export const EMAILJS_SERVICE_ID = 'service_abc1234'
export const EMAILJS_TEMPLATE_ID = 'template_xyz789'
export const EMAILJS_PUBLIC_KEY = 'tu_public_key_aqui'
```

Guarda el archivo y reinicia `npm run dev` (o vuelve a compilar con
`npm run build` / `npm run electron:build`). Desde ese momento, el código
llegará al correo real del cliente en vez de mostrarse en pantalla.

**Nota:** esto necesita internet para funcionar (EmailJS es un servicio en
la nube). En la versión de escritorio (Electron) también funciona, siempre
que la PC tenga conexión en ese momento; si no la hay, VIGÍA cae
automáticamente al "modo de prueba" mostrando el código en pantalla, para
que el cliente no se quede trabado sin poder entrar.
