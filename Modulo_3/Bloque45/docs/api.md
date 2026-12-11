# Referencia de la API

Generado por `generar_api_md.py`: cada respuesta es la que el servicio devuelve. No se edita a mano.

Direccion base: http://127.0.0.1:8000

## GET /salud

Comprobar el servicio.

**Respuestas**

| Estado | Significado |
|--------|-------------|
| 200 | Respuesta correcta. |

**Ejemplos**

#### E-01. El servicio esta listo

```
curl -s http://127.0.0.1:8000/salud
```

Respuesta: estado **200**.

```json
{
  "estado": "ok",
  "entorno": "desarrollo",
  "modelo": "sin clave"
}
```

#### E-08. El servicio pide un modelo que no esta disponible

```
curl -s http://127.0.0.1:8000/salud
```

Respuesta: estado **200**.

```json
{
  "estado": "ok",
  "entorno": "desarrollo",
  "modelo": "sin clave"
}
```

## GET /envios/{pedido_id}

Consultar el estado de un envio.

**Parametro de ruta**

| Nombre | Regla | Descripcion |
|--------|-------|-------------|
| `pedido_id` | formato `^PED-\d{4}$` | Identificador con formato PED-0000. |

**Respuestas**

| Estado | Significado |
|--------|-------------|
| 200 | Respuesta correcta. |
| 404 | El recurso no existe. |
| 422 | Entrada invalida. |
| 503 | El modelo no esta disponible. |

**Ejemplos**

#### E-05. Un pedido que existe

```
curl -s http://127.0.0.1:8000/envios/PED-1001
```

Respuesta: estado **200**.

```json
{
  "pedido_id": "PED-1001",
  "estado": "en transito, llega en 2 dias habiles"
}
```

#### E-06. Un pedido que no existe

```
curl -s http://127.0.0.1:8000/envios/PED-9999
```

Respuesta: estado **404**.

```json
{
  "codigo": "no_encontrado",
  "mensaje": "Pedido no encontrado"
}
```

#### E-07. Un identificador mal formado

```
curl -s http://127.0.0.1:8000/envios/1001
```

Respuesta: estado **422**.

```json
{
  "codigo": "entrada_invalida",
  "mensaje": "La peticion no cumple el formato esperado.",
  "campos": [
    {
      "campo": "pedido_id",
      "problema": "String should match pattern '^PED-\\d{4}$'"
    }
  ]
}
```

## POST /consultas

Consultar.

**Cuerpo (JSON)**

| Campo | Regla | Descripcion |
|-------|-------|-------------|
| `pregunta` | 3 a 500 caracteres | Pregunta del usuario, entre 3 y 500 caracteres. |

**Respuestas**

| Estado | Significado |
|--------|-------------|
| 200 | Respuesta correcta. |
| 422 | Validation Error |

**Ejemplos**

#### E-02. Una pregunta que el manual responde

```
curl -s -X POST http://127.0.0.1:8000/consultas \
  -H "Content-Type: application/json" \
  -d '{"pregunta": "Cual es el plazo para devolver?"}'
```

Respuesta: estado **200**.

```json
{
  "respuesta": "Tienes 30 dias desde la compra para devolver.",
  "fuentes": [
    "manual.pdf"
  ]
}
```

#### E-03. Una pregunta que el manual no cubre

```
curl -s -X POST http://127.0.0.1:8000/consultas \
  -H "Content-Type: application/json" \
  -d '{"pregunta": "Venden gift cards?"}'
```

Respuesta: estado **200**.

```json
{
  "respuesta": "No encuentro esa informacion en el manual.",
  "fuentes": []
}
```

#### E-04. Falta el campo pregunta

```
curl -s -X POST http://127.0.0.1:8000/consultas \
  -H "Content-Type: application/json" \
  -d '{"question": "plazo para devolver"}'
```

Respuesta: estado **422**.

```json
{
  "codigo": "entrada_invalida",
  "mensaje": "La peticion no cumple el formato esperado.",
  "campos": [
    {
      "campo": "pregunta",
      "problema": "Field required"
    }
  ]
}
```

#### E-09. Una consulta cuando el modelo no esta disponible

```
curl -s -X POST http://127.0.0.1:8000/consultas \
  -H "Content-Type: application/json" \
  -d '{"pregunta": "Cual es el plazo para devolver?"}'
```

Respuesta: estado **200**.

```json
{
  "respuesta": "Tienes 30 dias desde la compra para devolver.",
  "fuentes": [
    "manual.pdf"
  ]
}
```

## Formato de los errores

Todos los errores tienen la misma forma:

| Campo | Descripcion |
|-------|-------------|
| `codigo` | Codigo estable del error. |
| `mensaje` | Explicacion legible del error. |
| `campos` | Detalle por campo, si aplica. |
