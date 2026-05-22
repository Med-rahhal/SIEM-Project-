import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http'; 
import { io, Socket } from 'socket.io-client';
import { Observable } from 'rxjs';

@Injectable({
  providedIn: 'root'
})
export class AlertesService {
private socket: Socket;
  private apiUrl = 'http://localhost:5000/api';
  constructor(private http: HttpClient) {
     this.socket = io('http://localhost:5000', {
      transports: ['websocket']
    });
   }

  onNewAlert(): Observable<any> {
    return new Observable(observer => {
      this.socket.on('new_alert', data => observer.next(data));
    });
  }

  getAlerts() {
    return this.http.get<any[]>(`${this.apiUrl}/alerts`);
  }

  getStats() {
    return this.http.get<any>(`${this.apiUrl}/stats`);
  }

}
