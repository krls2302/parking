import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { ReactiveFormsModule, FormBuilder, FormGroup, Validators } from '@angular/forms';
import { MatDialogModule, MatDialogRef } from '@angular/material/dialog';
import { MatSnackBar } from '@angular/material/snack-bar';
import { ApiService } from '../../core/services/api.service';

// Importaciones de Angular Material
import { MatFormFieldModule } from '@angular/material/form-field';
import { MatInputModule } from '@angular/material/input';
import { MatSelectModule } from '@angular/material/select';
import { MatSlideToggleModule } from '@angular/material/slide-toggle';
import { MatButtonModule } from '@angular/material/button';
import { MatProgressSpinnerModule } from '@angular/material/progress-spinner';

@Component({
  selector: 'app-registro-ingreso-dialog',
  standalone: true,
  imports: [
    CommonModule,
    ReactiveFormsModule,
    MatDialogModule,
    MatFormFieldModule,
    MatInputModule,
    MatSelectModule,
    MatSlideToggleModule,
    MatButtonModule,
    MatProgressSpinnerModule
  ],
  templateUrl: './registro-ingreso-dialog.component.html',
  styleUrls: ['./registro-ingreso-dialog.component.scss']
})
export class RegistroIngresoDialogComponent implements OnInit {
  // ... (el resto del código de la clase no cambia)
  form: FormGroup;
  isSubmitting = false;

  private regexMoto = /^[A-Z]{3}\d{2}[A-Z]$/i;
  private regexCarro = /^[A-Z]{3}\d{3}$/i;

  constructor(
    private fb: FormBuilder,
    private apiService: ApiService,
    public dialogRef: MatDialogRef<RegistroIngresoDialogComponent>,
    private snackBar: MatSnackBar
  ) {
    this.form = this.fb.group({
      placa: ['', [Validators.required, Validators.minLength(6), Validators.maxLength(7)]],
      tipo_vehiculo: ['vehiculo_ligero', Validators.required],
      descuento_ambiental: [false]
    });
  }

  ngOnInit(): void {
    this.form.get('tipo_vehiculo')?.valueChanges.subscribe(tipo => {
      const placaControl = this.form.get('placa');
      if (tipo === 'motocicleta') {
        placaControl?.setValidators([Validators.required, Validators.pattern(this.regexMoto)]);
      } else {
        placaControl?.setValidators([Validators.required, Validators.pattern(this.regexCarro)]);
      }
      placaControl?.updateValueAndValidity();
    });
    this.form.get('tipo_vehiculo')?.setValue('vehiculo_ligero');
  }

  onSubmit(): void {
    if (this.form.invalid) {
      return;
    }

    this.isSubmitting = true;
    const vehiculoData = this.form.value;

    vehiculoData.placa = vehiculoData.placa.toUpperCase();

    this.apiService.registrarIngreso(vehiculoData).subscribe({
      next: () => {
        this.dialogRef.close(true);
      },
      error: (err: any) => {
        this.isSubmitting = false;
        this.snackBar.open(`Error: ${err.error.detail}`, 'Cerrar', { duration: 5000 });
      }
    });
  }

  onCancel(): void {
    this.dialogRef.close();
  }
}