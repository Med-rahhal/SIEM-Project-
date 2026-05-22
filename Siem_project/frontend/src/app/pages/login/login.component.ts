import { CommonModule } from '@angular/common';
import { Component } from '@angular/core';
import { FormBuilder, FormControl, FormGroup, ReactiveFormsModule, Validators } from '@angular/forms';
import { Router, RouterModule } from '@angular/router';
import { UserService } from '../../core/services/user.service';
import Swal from 'sweetalert2';
import { AuthService } from '../../core/services/auth.service';

@Component({
  selector: 'app-login',
  standalone: true,
  imports: [RouterModule, ReactiveFormsModule, CommonModule],
  templateUrl: './login.component.html',
  styleUrl: './login.component.css'
})
export class LoginComponent {

  loginForm: FormGroup;

  constructor( private fb: FormBuilder, private auth:AuthService , private router: Router ){

    let controls = {
      email: new FormControl( '' , [ Validators.required, Validators.email ] ),
      password: new FormControl( '' , [ Validators.required ] ),
    }

    this.loginForm = fb.group(controls);

  }

  
  login() {
    if (this.loginForm.invalid) {
      this.loginForm.markAllAsTouched();
      return;
    }

    const { email, password } = this.loginForm.value;

    this.auth.login(email, password).subscribe({
      next: (res: any) => {
        // Ici tu peux lire le rôle du user retourné par le backend
        const role = res.user?.role;

        // Redirection selon le rôle
        if (role === 'admin') {
          this.router.navigate(['/admin']);
        } else {
          this.router.navigate(['/analyste']);
        }
      },
     error: (err)=>{
        Swal.fire({
          position: "top-end",
          icon: "error",
          title: "Email or password invalid",
          showConfirmButton: false,
          timer: 1500
        });
      }
    });
  }
    
  
}



