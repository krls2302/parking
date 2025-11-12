import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common'; // Para *ngIf y pipes
import { MatSnackBar } from '@angular/material/snack-bar';
import { ApiService } from '../../core/services/api.service';
import { Vehiculo } from '../../models/vehiculo.model';

// Importaciones de Angular Material
import { MatTableModule } from '@angular/material/table';
import { MatProgressSpinnerModule } from '@angular/material/progress-spinner';

@Component({
  selector: 'app-historial',
  standalone: true,
  imports: [
    CommonModule,
    MatTableModule,
    MatProgressSpinnerModule
  ],
  templateUrl: './historial.component.html',
  styleUrls: ['./historial.component.scss']
})
export class HistorialComponent implements OnInit {
  // ... (el resto del código de la clase no cambia)
  isLoading = true;
  dataSource: Vehiculo[] = [];
  displayedColumns: string[] = ['placa', 'tipo_vehiculo', 'hora_ingreso', 'hora_salida', 'valor_cobrado', 'estado'];

  constructor(private apiService: ApiService, private snackBar: MatSnackBar) { }

  ngOnInit(): void {
    this.apiService.getVehiculos().subscribe({
      next: (data: Vehiculo[]) => {
        this.dataSource = data.sort((a, b) => new Date(b.hora_ingreso).getTime() - new Date(a.hora_ingreso).getTime());
        this.isLoading = false;
      },
      error: () => {
        this.snackBar.open('Error al cargar el historial.', 'Cerrar', { duration: 3000 });
        this.isLoading = false;
      }
    });
  }
}