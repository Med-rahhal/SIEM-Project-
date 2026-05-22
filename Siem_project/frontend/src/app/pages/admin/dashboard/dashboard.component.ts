import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { DashboardService } from '../../../core/services/dashboard.service';
import { Chart } from 'chart.js/auto';

@Component({
  selector: 'app-dashboard',
  standalone: true,
  imports: [CommonModule],
  templateUrl: './dashboard.component.html',
  styleUrls: ['./dashboard.component.css']
})
export class DashboardComponent implements OnInit {

  totalAlerts = 0;
  topSources: any[] = [];

  constructor(private dashboardService: DashboardService) {}

  ngOnInit(): void {
    this.loadStats();
  }

  loadStats() {
    this.dashboardService.getStats().subscribe(stats => {

      this.totalAlerts = stats.total_alerts;
      this.topSources = stats.top_sources;

      this.renderAttackChart(stats.by_attack);
      this.renderSeverityChart(stats.by_severity);
    });
  }

  renderAttackChart(data: any[]) {
    new Chart('attackChart', {
      type: 'bar',
      data: {
        labels: data.map(d => d.attack_type),
        datasets: [{
          label: 'Alertes par type',
          data: data.map(d => d.count)
        }]
      }
    });
  }

  renderSeverityChart(data: any[]) {
    new Chart('severityChart', {
      type: 'pie',
      data: {
        labels: data.map(d => d.severity),
        datasets: [{
          label: 'Sévérité',
          data: data.map(d => d.count)
        }]
      }
    });
  }
}
