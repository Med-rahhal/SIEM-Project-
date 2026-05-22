import { HttpClient } from '@angular/common/http';
import { Injectable } from '@angular/core';
import { Observable } from 'rxjs';

@Injectable({
  providedIn: 'root'
})
export class AuthService {
  private url ='http://localhost:5000/api'
  constructor(private http :HttpClient) { }

  login(email: string, password: string): Observable<any> {
    return this.http.post(`${this.url}/login`, { email, password }, { withCredentials: true });
    console.log(password,email)
  }

  register(firstname: string, lastname: string, email: string, password: string): Observable<any> {
    return this.http.post(`${this.url}/register`, { firstname, lastname, email, password }, { withCredentials: true });
  }

  logout(): Observable<any> {
    return this.http.post(`${this.url}/logout`, {}, { withCredentials: true });
  }
  }

