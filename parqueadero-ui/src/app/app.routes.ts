import { Routes } from '@angular/router';
import { DashboardComponent } from './components/dashboard/dashboard.component';
import { HistorialComponent } from './components/historial/historial.component';

export const routes: Routes = [
    { path: '', redirectTo: 'dashboard', pathMatch: 'full' },
    { path: 'dashboard', component: DashboardComponent },
    { path: 'historial', component: HistorialComponent },
    { path: '**', redirectTo: 'dashboard' }
];