from pydantic import BaseModel, Field
from datetime import date, datetime
from typing import Optional

class ConsultaBase(BaseModel):
    nombre_paciente: str = Field(..., example="Juan Pérez")
    dni: str = Field(..., example="12345678A")
    nombre_medico: str = Field(..., example="Dra. García")
    fecha: date = Field(..., example="2026-02-27")
    motivo: str = Field(..., example="Dolor de cabeza")
    diagnostico: str = Field(..., example="Migraña")
    estado: str = Field(..., example="cerrado")
    coste: float = Field(..., example=50.0)

class ConsultaCreate(ConsultaBase):
    pass

class Consulta(ConsultaBase):
    id: int
    creado_en: datetime

    class Config:
        orm_mode = True
