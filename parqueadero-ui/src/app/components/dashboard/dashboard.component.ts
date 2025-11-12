import { Component, OnDestroy, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common'; // Para *ngIf, *ngFor, pipes
import { MatDialog } from '@angular/material/dialog';
import { MatSnackBar } from '@angular/material/snack-bar';
import { Subscription } from 'rxjs';
import { ApiService } from '../../core/services/api.service';
import { Vehiculo } from '../../models/vehiculo.model';
import { RegistroIngresoDialogComponent } from '../registro-ingreso-dialog/registro-ingreso-dialog.component';

// Importaciones de Angular Material
import { MatCardModule } from '@angular/material/card';
import { MatButtonModule } from '@angular/material/button';
import { MatIconModule } from '@angular/material/icon';
import { MatProgressSpinnerModule } from '@angular/material/progress-spinner';

@Component({
  selector: 'app-dashboard',
  standalone: true,
  imports: [
    CommonModule,
    MatCardModule,
    MatButtonModule,
    MatIconModule,
    MatProgressSpinnerModule
  ],
  templateUrl: './dashboard.component.html',
  styleUrls: ['./dashboard.component.scss']
})
export class DashboardComponent implements OnInit, OnDestroy {
  // ... (el resto del código de la clase no cambia)
  motosActivas: Vehiculo[] = [];
  carrosActivos: Vehiculo[] = [];
  capacidadMotos = 6;
  capacidadCarros = 5;

  isLoading = true;
  private refreshSubscription: Subscription;

  constructor(
    private apiService: ApiService,
    public dialog: MatDialog,
    private snackBar: MatSnackBar
  ) {
    this.refreshSubscription = this.apiService.refreshNeeded$.subscribe(() => {
      this.cargarVehiculosActivos();
    });
  }

  ngOnInit(): void {
    this.cargarVehiculosActivos();
  }

  ngOnDestroy(): void {
    this.refreshSubscription.unsubscribe();
  }

  cargarVehiculosActivos(): void {
    this.isLoading = true;
    this.apiService.getVehiculos().subscribe({
      next: (data: Vehiculo[]) => {
        const activos = data.filter(v => v.activo);
        this.motosActivas = activos.filter(v => v.tipo_vehiculo === 'motocicleta');
        this.carrosActivos = activos.filter(v => v.tipo_vehiculo === 'vehiculo_ligero');
        this.isLoading = false;
      },
      error: (err: any) => {
        this.snackBar.open('Error al cargar los vehículos', 'Cerrar', { duration: 3000 });
        this.isLoading = false;
      }
    });
  }

  abrirDialogoRegistro(): void {
    const dialogRef = this.dialog.open(RegistroIngresoDialogComponent, {
      width: '400px'
    });

    dialogRef.afterClosed().subscribe(result => {
      if (result) {
        this.snackBar.open('Vehículo registrado con éxito', 'Cerrar', { duration: 3000 });
      }
    });
  }

  registrarSalida(vehiculo: Vehiculo): void {
    if (confirm(`¿Seguro que deseas registrar la salida del vehículo ${vehiculo.placa}?`)) {
      this.apiService.registrarSalida(vehiculo.id).subscribe({
        next: (salida: Vehiculo) => {
          this.snackBar.open(`Salida registrada. Valor a cobrar: $${salida.valor_cobrado}`, 'Cerrar', { duration: 5000 });
        },
        error: (err: any) => {
          this.snackBar.open(`Error: ${err.error.detail}`, 'Cerrar', { duration: 4000 });
        }
      });
    }
  }

  cerrarDia(): void {
    if (confirm('¿Estás seguro de que deseas cerrar el día? Se forzará la salida de todos los vehículos activos.')) {
      this.apiService.cerrarDia().subscribe({
        next: (res: any) => {
          const count = Array.isArray(res) ? res.length : 0;
          this.snackBar.open(`Cierre de día exitoso. Se procesaron ${count} salidas.`, 'Cerrar', { duration: 4000 });
        },
        error: (err: any) => this.snackBar.open('Error al cerrar el día.', 'Cerrar', { duration: 3000 })
      });
    }
  }
}