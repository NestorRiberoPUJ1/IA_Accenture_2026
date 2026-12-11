# Asistente de soporte

Responde preguntas sobre devoluciones y envíos y cita la fuente de
cada respuesta. Los datos son simulados: solo existen los pedidos
PED-1001 y PED-1002. Tiene tres operaciones: GET /salud,
POST /consultas y GET /envios/{pedido_id}.

## Requisitos

- Docker con Compose. Comprueba con `docker compose version`.
- Los puertos 8000 y 8080 libres.

## Configuración

1. Copia el archivo de ejemplo: `cp .env.example .env`
2. `GEMINI_API_KEY` (secreto): puede quedar vacía; el servicio
   arranca con el modelo simulado.

## Cómo arrancar

    docker compose up -d --build

API: http://127.0.0.1:8000/docs. Interfaz: http://127.0.0.1:8080

## Cómo comprobar que funciona

`docker compose ps` debe mostrar `api` e `interfaz` en `healthy`,
y `GET /salud` debe devolver `"estado":"ok"`.

## Decisiones y limitaciones

- Recuperación por palabras clave, sin embeddings (D-01).
- No distingue el sentido de una palabra (LIM-01).
  
## Problemas frecuentes

- El puerto 8000 está ocupado: detén el otro programa o cambia el
  número de la izquierda en `ports` de `compose.yaml`.