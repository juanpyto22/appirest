from sqlalchemy.orm import Session
from . import models, schemas
from datetime import datetime

def get_consultas(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Consulta).offset(skip).limit(limit).all()

def get_consulta(db: Session, consulta_id: int):
    return db.query(models.Consulta).filter(models.Consulta.id == consulta_id).first()

def create_consulta(db: Session, consulta: schemas.ConsultaCreate):
    db_consulta = models.Consulta(**consulta.dict(), creado_en=datetime.utcnow())
    db.add(db_consulta)
    db.commit()
    db.refresh(db_consulta)
    return db_consulta

def update_consulta(db: Session, consulta_id: int, consulta: schemas.ConsultaCreate):
    db_consulta = get_consulta(db, consulta_id)
    if db_consulta:
        for key, value in consulta.dict().items():
            setattr(db_consulta, key, value)
        db.commit()
        db.refresh(db_consulta)
    return db_consulta

def delete_consulta(db: Session, consulta_id: int):
    db_consulta = get_consulta(db, consulta_id)
    if db_consulta:
        db.delete(db_consulta)
        db.commit()
    return db_consulta
