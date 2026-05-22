import { Component } from '@angular/core';
import { FormBuilder, FormGroup, FormControl,Validators,ReactiveFormsModule } from '@angular/forms';
import { Router, RouterModule } from '@angular/router';
import { AuthService } from '../../core/services/auth.service';
import { CommonModule } from '@angular/common';

@Component({
  selector: 'app-register',
  standalone: true,
  imports: [RouterModule , ReactiveFormsModule, CommonModule],
  templateUrl: './register.component.html',
  styleUrl: './register.component.css'
})
export class RegisterComponent {
registerForm : FormGroup;
 constructor(private fb: FormBuilder, private auth: AuthService, private router: Router) {

    let controls = {
      firstname: new FormControl('', [Validators.required]),
      lastname: new FormControl('', [Validators.required]),
      email: new FormControl('', [Validators.required, Validators.email]),
      password: new FormControl('', [Validators.required])
    };

    this.registerForm = fb.group(controls);
  }

createAccount() {
  const { firstname, lastname, email, password } = this.registerForm.value;

  this.auth.register(firstname, lastname, email, password).subscribe({
    next: (res) => {
      this.router.navigate(['/login']);
    },
    error: (err) => {
      alert(err.error?.message || "Erreur lors de la création du compte");
    }
  });
}

}
   


