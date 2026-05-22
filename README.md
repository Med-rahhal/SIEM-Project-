# 🛡️ IDS / SIEM / SOAR Project

## 📌 Description

Ce projet est un système **IDS + SIEM + SOAR** permettant de détecter, analyser et répondre automatiquement aux attaques réseau.

Il combine :
- Détection d’attaques (Kali Linux)
- Analyse (Machine Learning sur VM RedHat)
- API centralisée (Flask)
- Stockage des alertes (MySQL)
- Réponse automatique (Ansible SOAR)
- Visualisation des données (Dashboard futur)

---

## 🏗️ Architecture

- **Machine 1 (Kali Linux)** → génération d’attaques  
- **Machine 2 (RedHat / AlmaLinux)** → IDS + ML + SOAR  
- **Machine 3 (Windows / Flask Server)** → API + Base de données + Dashboard  

---

## 🔄 Workflow

Attaques → Détection IDS → ML Classification → SOAR (Ansible) → Flask API → MySQL → Dashboard

---

## ⚙️ Technologies

- Python / Flask
- MySQL (XAMPP)
- Machine Learning (scikit-learn)
- Ansible
- VMware (réseau Bridged)
- REST API (HTTP)

---

## 📡 API

- `GET /` → test serveur
- `GET /db-test` → test MySQL
- `POST /alert` → recevoir une alerte IDS

---

## 🗄️ Base de données

Table `alerts` :
- source IP
- destination IP
- type d’attaque
- sévérité
- confiance ML
- action (block/alert)

---

## 🚀 Status

✔ Flask API opérationnel  
✔ MySQL connecté  
✔ Communication entre VMs active  
🔜 ML + Dashboard + Ansible SOAR
