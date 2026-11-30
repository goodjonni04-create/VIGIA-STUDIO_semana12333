import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  // Rutas relativas en el build: así funciona igual servido por un navegador
  // que cargado directo desde disco (file://) dentro de la app de escritorio
  // (Electron). Con rutas absolutas ("/assets/...") la app de escritorio
  // queda en blanco porque no hay servidor detrás del file://.
  base: './',
  // El motor de recomendación (Java) corre en el puerto 8080: el front lo llama como /api/...
  server: { proxy: { '/api': 'http://localhost:8080' } },
  // Evita que Vite empaquete dos copias de TensorFlow.js (una para el paquete
  // "tfjs" y otra para los modelos): eso rompe el registro de backends/kernels.
  resolve: {
    dedupe: ['@tensorflow/tfjs', '@tensorflow/tfjs-core', '@tensorflow/tfjs-converter', '@tensorflow/tfjs-backend-webgl', '@tensorflow/tfjs-backend-cpu'],
  },
  optimizeDeps: {
    include: ['@tensorflow/tfjs', '@tensorflow-models/mobilenet'],
  },
})

