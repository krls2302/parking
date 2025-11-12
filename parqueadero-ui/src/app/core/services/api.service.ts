import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable, Subject } from 'rxjs';
import { tap } from 'rxjs/operators';
import { Vehiculo, VehiculoCreate } from '../../models/vehiculo.model';

@Injectable({
  providedIn: 'root'
})
export class ApiService {
  // Usamos /api para que el proxy lo redirija
  private apiUrl = '/api';

  // Subject para notificar a los componentes que deben refrescar los datos
  private _refreshNeeded$ = new Subject<void>();

  constructor(private http: HttpClient) { }

  get refreshNeeded$() {
    return this._refreshNeeded$;
  }

  getVehiculos(): Observable<Vehiculo[]> {
    return this.http.get<Vehiculo[]>(`${this.apiUrl}/vehiculos`);
  }

  registrarIngreso(vehiculo: VehiculoCreate): Observable<Vehiculo> {
    return this.http.post<Vehiculo>(`${this.apiUrl}/ingreso`, vehiculo).pipe(
      tap(() => {
        this._refreshNeeded$.next(); // Notifica que hay cambios
      })
    );
  }

  registrarSalida(id: number): Observable<Vehiculo> {
    return this.http.post<Vehiculo>(`${this.apiUrl}/salida/${id}`, {}).pipe(
      tap(() => {
        this._refreshNeeded$.next(); // Notifica que hay cambios
      })
    );
  }

  cerrarDia(): Observable<any> {
    return this.http.post<any>(`${this.apiUrl}/cerrar-dia`, {}).pipe(
      tap(() => {
        this._refreshNeeded$.next();
      })
    );
  }
}