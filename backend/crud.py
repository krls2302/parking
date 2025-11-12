# backend/app/crud.py

from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from datetime import datetime, timezone
import math
import re

from . import models, schemas

# --- Constantes Corregidas ---
# Los nombres de las claves deben coincidir con los valores en schemas.py y models.py
TARIFAS = {"motocicleta": 62, "vehiculo_ligero": 120}  # <-- CORRECCIÓN: Nombres de claves
CAPACIDAD = {"motocicleta": 6, "vehiculo_ligero": 5} # <-- CORRECCIÓN: Nombres de claves
DESCUENTO_AMBIENTAL = 0.25

# --- Funciones de Ayuda Corregidas ---

def validar_placa(placa: str, tipo_vehiculo: str):
    placa = placa.upper()
    if tipo_vehiculo == "motocicleta" and not re.match(r"^[A-Z]{3}\d{2}[A-Z]$", placa):
        # <-- CORRECCIÓN: Usar HTTPException para errores claros
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Formato de placa de moto inválido (AAA12G)")
    if tipo_vehiculo == "vehiculo_ligero" and not re.match(r"^[A-Z]{3}\d{3}$", placa):
        # <-- CORRECCIÓN: Usar HTTPException
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Formato de placa de vehículo inválido (AAA123)")
    return placa

def get_total_vehiculos_activos(db: Session, tipo_vehiculo: str):
    # <-- CORRECCIÓN: Usar el nombre de columna correcto 'tipo_vehiculo'
    return db.query(models.Vehiculo).filter(models.Vehiculo.tipo_vehiculo == tipo_vehiculo, models.Vehiculo.activo == True).count()

def get_plaza_disponible(db: Session, tipo_vehiculo: str) -> int:
    """Lógica mejorada para encontrar el primer hueco libre."""
    plazas_ocupadas_query = db.query(models.Vehiculo.plaza_asignada).filter(
        models.Vehiculo.tipo_vehiculo == tipo_vehiculo, 
        models.Vehiculo.activo == True
    )
    plazas_ocupadas = {plaza for (plaza,) in plazas_ocupadas_query.all()}
    
    capacidad_max = CAPACIDAD[tipo_vehiculo]
    
    for plaza in range(1, capacidad_max + 1):
        if plaza not in plazas_ocupadas:
            return plaza
    return 0

# --- Funciones Principales CRUD Corregidas ---

def crear_ingreso(db: Session, vehiculo: schemas.VehiculoCreate):   
    # 1. Validar y normalizar placa
    placa_validada = validar_placa(vehiculo.placa, vehiculo.tipo_vehiculo)
    
    # 2. Verificar si el vehículo ya está adentro
    if db.query(models.Vehiculo).filter(models.Vehiculo.placa == placa_validada, models.Vehiculo.activo == True).first():
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Este vehículo ya está registrado y no ha salido.")

    # 3. Verificar capacidad
    if get_total_vehiculos_activos(db, vehiculo.tipo_vehiculo) >= CAPACIDAD[vehiculo.tipo_vehiculo]:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=f"No hay plazas disponibles para {vehiculo.tipo_vehiculo}.")

    # 4. Asignar plaza (lógica mejorada)
    plaza = get_plaza_disponible(db, vehiculo.tipo_vehiculo)
    
    # 5. Crear el nuevo registro
    nuevo_vehiculo_db = models.Vehiculo(
        placa=placa_validada,
        tipo_vehiculo=vehiculo.tipo_vehiculo,
        descuento_ambiental=vehiculo.descuento_ambiental,
        plaza_asignada=plaza,
        hora_ingreso=datetime.now()
    )
    db.add(nuevo_vehiculo_db)
    db.commit()
    db.refresh(nuevo_vehiculo_db)
    return nuevo_vehiculo_db

def registrar_salida(db: Session, vehiculo_id: int):
    vehiculo = db.query(models.Vehiculo).filter(models.Vehiculo.id == vehiculo_id).first()
    
    if not vehiculo:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Vehículo no encontrado.")
    if not vehiculo.activo:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Este vehículo ya registró su salida.")

    vehiculo.hora_salida = datetime.now(vehiculo.hora_ingreso.tzinfo)

    # Redondear horas hacia arriba
    horas_totales = (vehiculo.hora_salida - vehiculo.hora_ingreso).total_seconds() / 3600
    horas_cobradas = math.ceil(horas_totales)
    if horas_cobradas == 0: horas_cobradas = 1 # Mínimo 1 hora

    # <-- CORRECCIÓN: Usar nombres de campo correctos del modelo
    valor = horas_cobradas * TARIFAS[vehiculo.tipo_vehiculo]
    if vehiculo.descuento_ambiental:
        valor *= (1 - DESCUENTO_AMBIENTAL)
        
    vehiculo.valor_cobrado = round(valor, 2)
    vehiculo.activo = False

    db.commit()
    db.refresh(vehiculo)
    return vehiculo

def cerrar_dia(db: Session):
    activos = db.query(models.Vehiculo).filter(models.Vehiculo.activo == True).all()
    salidas_procesadas = []
    for v in activos:
        salida_registrada = registrar_salida(db, v.id)
        salidas_procesadas.append(salida_registrada)
        
    # <-- CORRECCIÓN: Devolver la lista de vehículos procesados es más útil para el frontend
    return salidas_procesadas

def get_vehiculos(db: Session, skip: int = 0, limit: int = 100):
    # <-- CORRECCIÓN: Renombrada y con paginación
    return db.query(models.Vehiculo).order_by(models.Vehiculo.id.desc()).offset(skip).limit(limit).all()

def delete_vehiculo(db: Session, vehiculo_id: int):
    # <-- CORRECCIÓN: Renombrada para coincidir con el main.py
    vehiculo = db.query(models.Vehiculo).filter(models.Vehiculo.id == vehiculo_id).first()
    if not vehiculo:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Vehículo no encontrado.")
    
    db.delete(vehiculo)
    db.commit()
    return {"message": f"Registro con ID {vehiculo_id} eliminado exitosamente."}

# (Opcional) Puedes añadir la función de update si la necesitas en tu main.py
def update_vehiculo(db: Session, vehiculo_id: int, vehiculo_update: schemas.VehiculoUpdate):
    db_vehiculo = db.query(models.Vehiculo).filter(models.Vehiculo.id == vehiculo_id).first()
    if not db_vehiculo:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Vehículo no encontrado.")
    
    update_data = vehiculo_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_vehiculo, key, value)
        
    db.commit()
    db.refresh(db_vehiculo)
    return db_vehiculo