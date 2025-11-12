from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

# <-- CORRECCIÓN: Asegúrate de importar los esquemas que realmente usas
from . import models, schemas, crud 
from .database import engine, Base, get_db

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API Parqueadero FastAPI", 
    version="1.0",
    # <-- MEJORA: Añade descripciones para la documentación automática
    description="API para la gestión de un parqueadero."
)

# --- Endpoints Corregidos y Mejorados ---

@app.post("/ingreso", response_model=schemas.VehiculoOut, status_code=201, summary="Registrar Ingreso de Vehículo")
def crear_ingreso_vehiculo(vehiculo: schemas.VehiculoCreate, db: Session = Depends(get_db)):
    # <-- CORRECCIÓN: Se elimina el bloque try/except.
    # Dejamos que las HTTPException del crud se propaguen directamente.
    return crud.crear_ingreso(db, vehiculo)

@app.post("/salida/{id}", response_model=schemas.VehiculoOut, summary="Registrar Salida de Vehículo")
def registrar_salida_vehiculo(id: int, db: Session = Depends(get_db)):
    # <-- CORRECCIÓN: Se elimina el bloque try/except y se usa un nombre más descriptivo.
    return crud.registrar_salida(db, id)

@app.get("/vehiculos", response_model=List[schemas.VehiculoOut], summary="Listar Todos los Registros")
def leer_vehiculos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    # <-- CORRECCIÓN: Se llama a la función correcta 'get_vehiculos' y se añade paginación.
    vehiculos = crud.get_vehiculos(db, skip=skip, limit=limit)
    return vehiculos

@app.delete("/vehiculos/{id}", summary="Eliminar un Falso Positivo")
def eliminar_vehiculo(id: int, db: Session = Depends(get_db)):
    # <-- CORRECCIÓN: Se llama a la función correcta 'delete_vehiculo'.
    return crud.delete_vehiculo(db, id)

@app.post("/cerrar-dia", response_model=List[schemas.VehiculoOut], summary="Cerrar Operaciones del Día")
def cerrar_dia_operaciones(db: Session = Depends(get_db)):
    # <-- MEJORA: Se añade un response_model para que la API esté mejor documentada.
    return crud.cerrar_dia(db)