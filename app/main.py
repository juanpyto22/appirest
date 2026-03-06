
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from . import models, schemas, crud
from .database import SessionLocal, engine, Base

app = FastAPI(title="API Consultoría Médica")

# Crear tablas
Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/", tags=["root"])
def read_root():
    return {"message": "API de Consultoría Médica"}

@app.post("/consultas/", response_model=schemas.Consulta, tags=["consultas"])
def create_consulta(consulta: schemas.ConsultaCreate, db: Session = Depends(get_db)):
    return crud.create_consulta(db, consulta)

@app.get("/consultas/", response_model=list[schemas.Consulta], tags=["consultas"])
def read_consultas(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_consultas(db, skip=skip, limit=limit)

@app.get("/consultas/{consulta_id}", response_model=schemas.Consulta, tags=["consultas"])
def read_consulta(consulta_id: int, db: Session = Depends(get_db)):
    db_consulta = crud.get_consulta(db, consulta_id)
    if db_consulta is None:
        raise HTTPException(status_code=404, detail="Consulta no encontrada")
    return db_consulta

@app.put("/consultas/{consulta_id}", response_model=schemas.Consulta, tags=["consultas"])
def update_consulta(consulta_id: int, consulta: schemas.ConsultaCreate, db: Session = Depends(get_db)):
    db_consulta = crud.update_consulta(db, consulta_id, consulta)
    if db_consulta is None:
        raise HTTPException(status_code=404, detail="Consulta no encontrada")
    return db_consulta

@app.delete("/consultas/{consulta_id}", response_model=schemas.Consulta, tags=["consultas"])
def delete_consulta(consulta_id: int, db: Session = Depends(get_db)):
    db_consulta = crud.delete_consulta(db, consulta_id)
    if db_consulta is None:
        raise HTTPException(status_code=404, detail="Consulta no encontrada")
    return db_consulta
