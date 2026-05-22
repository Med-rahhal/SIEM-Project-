import { Component, OnInit } from '@angular/core';
import { AlertesService } from '../../../core/services/alertes.service';
import { DashboardService } from '../../../core/services/dashboard.service';

import { CommonModule } from '@angular/common';
import { Router, RouterModule } from '@angular/router';
import { FormBuilder, FormControl, FormGroup, ReactiveFormsModule, Validators } from '@angular/forms';
import { FormsModule } from '@angular/forms'; // <-- Ajoute ça

@Component({
  selector: 'app-alertes',
  templateUrl: './alertes.component.html',
 standalone: true,                     // ✅ Composant standalone Angular 17
  imports: [CommonModule, FormsModule], 
  styleUrls: ['./alertes.component.css']
})

export class AlertesComponent implements OnInit {

  alerts: any[] = [];
  filteredAlerts: any[] = [];
  totalAlerts = 0; 
  filterIP = '';
  filterType = '';

  constructor(private alertService: AlertesService ,private dashboardService: DashboardService ) {} // <-- doit matcher le type de la classe

  ngOnInit(): void {
     this.loadStats();
    // Historique
  
    this.alertService.getAlerts().subscribe(data => {
      this.alerts = data;
      this.filteredAlerts = data;
    });

    // Temps réel
    this.alertService.onNewAlert().subscribe(alert => {
      this.alerts.unshift(alert);
      this.applyFilter();
    });

  }

  applyFilter() {
    this.filteredAlerts = this.alerts.filter(a =>
      (!this.filterIP || a.source_ip?.includes(this.filterIP)) &&
      (!this.filterType || a.attack_type?.includes(this.filterType))
    );
  }

    loadStats() {
    this.dashboardService.getStats().subscribe(stats => {

      this.totalAlerts = stats.total_alerts;

     
    });
  }
}
