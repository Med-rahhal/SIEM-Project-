import { Component } from '@angular/core';
import { RouterModule, RouterOutlet } from '@angular/router';
import { FormsModule } from '@angular/forms'; // <-- Ajoute ça

@Component({
  selector: 'app-admin',
  standalone: true,
  imports: [RouterOutlet,RouterModule,FormsModule],
  templateUrl: './admin.component.html',
  styleUrl: './admin.component.css'
})
export class AdminComponent {

}
