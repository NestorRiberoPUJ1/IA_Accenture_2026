# IA_Accenture_2026
Instructor Especialización IA

uvicorn servicio.main:app --reload                             

docker build -t asistente-soporte:0.3 .
docker run -d --name soporte -p 8000:8000 asistente-soporte:0.3  
docker run -d --name soporte -p 8000:8000 -e GEMINI_API_KEY=clave-falsa-123 -e ENTORNO=produccion asistente-soporte:0.3
docker run -d --name soporte -p 8000:8000 --env-file .env  asistente-soporte:0.3
docker logs soporte 
curl -i -s http://127.0.0.1:8000/salud
docker stop soporte 
docker rm soporte

docker compose config --quiet  
docker compose up -d --build
docker compose up -d --build --wait --wait-timeout 120
docker compose logs --tail 3 interfaz api
docker compose ps --format 'table {{.Service}}\t{{.Image}}\t{{.Status}}\t{{.Ports}}'
docker compose down

## Limitaciones conocidas

- **La recuperación por palabras no distingue el sentido.** Una
  pregunta como "¿Cómo envío una reclamación?" contiene "envío" y
  recibe la respuesta sobre plazos de envío. Escenario MP-08 de
  `docs/matriz_modelo.md`, clasificado como limitación.