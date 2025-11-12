# backend/app/schemas.py

from pydantic import BaseModel, Field, field_validator
from typing import Optional
from datetime import datetime

TIPOS_VEHICULO_PERMITIDOS = ["motocicleta", "vehiculo_ligero"]

class VehiculoBase(BaseModel):
    placa: str
    
    # <-- CORRECCIÓN: Nombre de campo consistente
    tipo_vehiculo: str
    
    # <-- CORRECCIÓN: Nombre de campo consistente
    descuento_ambiental: bool = False

    # <-- MEJORA: Añadir validadores para robustez
    @field_validator('placa')
    def normalizar_placa(cls, v):
        return v.upper()

    @field_validator('tipo_vehiculo')
    def tipo_vehiculo_valido(cls, v):
        if v.lower() not in TIPOS_VEHICULO_PERMITIDOS:
            raise ValueError(f"Tipo de vehículo no válido. Permitidos: {', '.join(TIPOS_VEHICULO_PERMITIDOS)}")
        return v.lower()


class VehiculoCreate(VehiculoBase):
    pass


class VehiculoUpdate(BaseModel):
    # <-- CORRECCIÓN: Usar nombres de campo consistentes
    placa: Optional[str] = None
    tipo_vehiculo: Optional[str] = None
    descuento_ambiental: Optional[bool] = None


class VehiculoOut(VehiculoBase):
    id: int
    plaza_asignada: int
    hora_ingreso: datetime
    hora_salida: Optional[datetime] = None
    valor_cobrado: Optional[float] = None # <-- MEJORA: Puede ser nulo si no ha salido
    activo: bool

    class Config:
        # <-- MEJORA: `from_attributes` es la forma moderna de Pydantic v2
        from_attributes = True