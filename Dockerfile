# ---------- 1) Compila React (Vite) ----------
FROM node:20-bookworm-slim AS web
WORKDIR /app
ENV ELECTRON_SKIP_BINARY_DOWNLOAD=1
COPY package.json package-lock.json ./
RUN npm ci
COPY . .
RUN npm run build

# ---------- 2) Compila Java (JDK 17) ----------
FROM eclipse-temurin:17-jdk AS java
WORKDIR /app
COPY java/src ./src
RUN mkdir bin && javac -encoding UTF-8 -d bin $(find src -name "*.java")

# ---------- 3) Imagen final: JRE + curl ----------
FROM eclipse-temurin:17-jre
RUN apt-get update \
 && apt-get install -y --no-install-recommends curl ca-certificates \
 && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY --from=java /app/bin ./bin
COPY --from=web  /app/dist ./dist

ENV ORDS_URL=https://oracleapex.com/ords/vigiastudio_12
ENV WEB_DIR=/app/dist
# ORDS_TRANSPORTE queda en auto (prueba java -> curl -> powershell).
# EMPLEADO_PASS se pone en el panel de Render (NO aqui).
# PORT lo da Render.

EXPOSE 8080
CMD ["java", "-Xmx384m", "-Dfile.encoding=UTF-8", "-cp", "bin", "vigia.reco.Servidor"]
