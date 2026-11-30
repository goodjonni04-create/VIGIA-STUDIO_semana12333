# Subir VIGIA a Render (para el amigo)

Este zip ya trae TODO: proyecto con el arreglo de Oracle (curl), Dockerfile y .dockerignore.

## Antes de empezar
- Cuenta en GitHub y en Render (plan gratis) y Git instalado.
- Pidele al dueño la clave EMPLEADO_PASS.

## Paso 1: GitHub
1. github.com -> New repository -> nombre `vigia` -> SIN README -> Create.
2. Descomprime el zip. Abre PowerShell y corre (cambia la ruta y TU_USUARIO):

    cd RUTA\DE\LA\CARPETA\VIGIA-STUDIO_semana12
    git init
    git add .
    git commit -m "VIGIA para Render"
    git branch -M main
    git remote add origin https://github.com/TU_USUARIO/vigia.git
    git push -u origin main

3. En GitHub debe verse `Dockerfile` en la raiz y NO debe estar node_modules.

## Paso 2: Render
1. render.com -> New + -> Web Service -> conecta GitHub -> repo `vigia`.
2. Language: Docker | Branch: main | Instance Type: Free.
3. Environment Variables:   EMPLEADO_PASS = la clave del dueño
4. Advanced -> Health Check Path:   /healthz
5. Create Web Service. El primer build tarda 5-10 min.

## Paso 3: Probar (cuando diga "Live")
- Web:     https://NOMBRE.onrender.com
- Estado:  https://NOMBRE.onrender.com/api/oracle/estado
  (pide usuario y clave: usuario `empleado`, clave = EMPLEADO_PASS)
  Debe salir "conectado":true y "datos":"oracle".
- Si sale "datos":"simulado": abrir https://NOMBRE.onrender.com/api/oracle/recargar

## Si falla
- Error de build: copiar el texto exacto del log y mandarselo al dueño.
- "datos":"simulado" o 403: copiar las lineas [Oracle] del log de Render.
  Opcional: agregar la variable ORDS_TRANSPORTE=curl.
- Plan gratis: se duerme y la primera carga tarda ~1 minuto.
- Claves solo en variables de Render, nunca dentro de archivos.

## Local (el dueño)
    cd RUTA\VIGIA-STUDIO_semana12
    npm install
    $env:ORDS_TRANSPORTE='curl'
    npm run dev:all
