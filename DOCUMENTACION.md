# Documentación de la API REST de Consultoría Médica

La API está construida con FastAPI y expone endpoints CRUD para la gestión de consultas médicas.

## Ejecución local

```bash
uvicorn app.main:app --reload
```

## Endpoints principales

- `GET /consultas/` — Listar todas las consultas
- `GET /consultas/{id}` — Obtener una consulta por ID
- `POST /consultas/` — Crear una nueva consulta
- `PUT /consultas/{id}` — Actualizar una consulta existente
- `DELETE /consultas/{id}` — Eliminar una consulta

La documentación interactiva está disponible en `/docs` (Swagger UI) y `/redoc` (ReDoc).

## Validaciones
- Todos los campos son obligatorios excepto `id` y `creado_en` (autogenerados).
- El campo `dni` debe ser único por paciente.
- El campo `fecha` debe tener formato YYYY-MM-DD.
- El campo `coste` debe ser numérico.

## Estructura de la base de datos
Ver archivo `models.py` para detalles de la tabla `consultas`.
