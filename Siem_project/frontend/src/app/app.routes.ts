import { Routes } from '@angular/router';

export const routes: Routes = [
    { path: '' , loadComponent : ()=>import('./pages/home/home.component').then( c=>c.HomeComponent ) },
    { path: 'about' , loadComponent : ()=>import('./pages/about/about.component').then( c=>c.AboutComponent ) },
   
    { path: 'login'  , loadComponent : ()=>import('./pages/login/login.component').then( c=>c.LoginComponent ) },
    { path: 'register'  , loadComponent : ()=>import('./pages/register/register.component').then( c=>c.RegisterComponent ) },
    
    
    { path: 'admin' , loadComponent : ()=>import('./pages/admin/admin.component').then( c=>c.AdminComponent ) , children: [

        { path: '' , loadComponent : ()=>import('./pages/admin/dashboard/dashboard.component').then( c=>c.DashboardComponent ) },
        { path: 'profile' , loadComponent : ()=>import('./pages/admin/profile/profile.component').then( c=>c.ProfileComponent ) },
        { path: 'alertes' , loadComponent : ()=>import('./pages/admin/alertes/alertes.component').then( c=>c.AlertesComponent ) },
        { path: 'reports' , loadComponent : ()=>import('./pages/admin/reports/reports.component').then( c=>c.ReportsComponent ) },


    ] },
]; 

