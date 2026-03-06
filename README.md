# Requisitos para la API REST de Consultoría Médica

- Framework: FastAPI
- Validaciones: Pydantic
- Base de datos: SQL (ORM sugerido: SQLAlchemy)
- Tabla: consultas

## Campos de la tabla consultas
- id (int, PK)
- nombre_paciente (str)
- dni (str)
- nombre_medico (str)
- fecha (date)
- motivo (str)
- diagnostico (str)
- estado (str)
- coste (float)
- creado_en (datetime)

## Endpoints requeridos
- CRUD completo sobre la tabla consultas
- Documentación automática (Swagger)

## Estructura sugerida
- app/
  - main.py
  - models.py
  - schemas.py
  - crud.py
  - database.py

## Instalación de dependencias
- fastapi
- uvicorn
- sqlalchemy
- pydantic

## Ejecución
```bash
uvicorn app.main:app --reload
```
