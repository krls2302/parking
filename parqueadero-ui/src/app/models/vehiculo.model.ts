export interface Vehiculo {
  id: number;
  placa: string;
  tipo_vehiculo: 'motocicleta' | 'vehiculo_ligero';
  descuento_ambiental: boolean;
  hora_ingreso: string; // Formato ISO 8601
  hora_salida?: string;
  plaza_asignada: number;
  valor_cobrado?: number;
  activo: boolean;
}

export interface VehiculoCreate {
  placa: string;
  tipo_vehiculo: 'motocicleta' | 'vehiculo_ligero';
  descuento_ambiental: boolean;
}