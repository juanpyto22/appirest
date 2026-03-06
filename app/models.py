from sqlalchemy import Column, Integer, String, Date, DateTime, Float
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class Consulta(Base):
    __tablename__ = "consultas"

    id = Column(Integer, primary_key=True, index=True)
    nombre_paciente = Column(String, nullable=False)
    dni = Column(String, nullable=False, index=True)
    nombre_medico = Column(String, nullable=False)
    fecha = Column(Date, nullable=False)
    motivo = Column(String, nullable=False)
    diagnostico = Column(String, nullable=False)
    estado = Column(String, nullable=False)
    coste = Column(Float, nullable=False)
    creado_en = Column(DateTime, default=datetime.utcnow)
