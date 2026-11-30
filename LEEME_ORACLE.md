# Oracle por REST: transportes y reintentos
- OracleRest.java prueba 3 vias y usa la primera que responda sin firewall: java -> curl -> powershell.
- Variable opcional ORDS_TRANSPORTE = auto | java | curl | powershell.
- Si Oracle falla: pausa de 45 s sin spam de logs, y se sigue con datos simulados.
- Al arrancar: 3 intentos; luego cada 60 s hasta cargar Oracle.
- Encuestas que no se pudieron guardar: quedan en cola y se suben solas.
- GET /api/oracle/estado  -> conectado, datos (oracle|simulado), transporte, encuestasPendientes
- GET /api/oracle/recargar -> vuelve a leer Oracle y reentrena
- GET /healthz -> publico, para el health check de Render
- USUARIOS no se expone por REST.
