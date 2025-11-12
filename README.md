# Proyecto Parqueadero Full-Stack (FastAPI + Angular)

Este proyecto es un sistema completo para la gestión de un parqueadero, construido con una API RESTful en **FastAPI** para el backend y una interfaz de usuario reactiva con **Angular** para el frontend.

El sistema permite registrar ingresos y salidas de vehículos, calcular costos basados en el tiempo de estadía, gestionar la capacidad del parqueadero y aplicar descuentos, todo ello con una arquitectura modular y profesional.

![Dashboard del Proyecto](httpss://i.ibb.co/L58wL5p/dashboard-parqueadero.png) 
*(Recomendación: Sube una captura de pantalla de tu app a un servicio como [ImgBB](https://imgbb.com/) o similar y reemplaza esta URL)*

---

## ✨ Características Principales

-   **Backend Robusto:** API construida con Python 3.11+, FastAPI y SQLAlchemy.
-   **Frontend Moderno:** Interfaz de usuario dinámica y reactiva creada con Angular y Angular Material.
-   **Reglas de Negocio Claras:** Gestión de tarifas por tipo de vehículo, capacidad máxima y descuentos ambientales.
-   **Base de Datos Local:** Utiliza SQLite para una configuración y despliegue sencillos en desarrollo.
-   **Validación de Datos:** Validación estricta tanto en el frontend (formularios reactivos) como en el backend (Pydantic).
-   **Documentación Automática de API:** Endpoints documentados con Swagger UI, accesible al ejecutar el backend.

---

## 🛠️ Entorno de Desarrollo (WSL)

Este proyecto está diseñado y optimizado para ser ejecutado en el **Subsistema de Windows para Linux (WSL)**. Todos los comandos y configuraciones asumen que estás trabajando dentro de una distribución de Linux en WSL (como Ubuntu).

### Requisitos Previos

Asegúrate de tener instalado lo siguiente en tu entorno WSL:

1.  **Python 3.11+ y venv:**
    ```bash
    sudo apt update
    sudo apt install python3.11 python3.11-venv
    ```

2.  **Node.js (v18+) y npm:** Se recomienda instalarlo a través de `nvm` (Node Version Manager).
    ```bash
    curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.39.7/install.sh | bash
    source ~/.bashrc
    nvm install --lts
    ```

3.  **Angular CLI:**
    ```bash
    npm install -g @angular/cli
    ```

---

## 🚀 Guía de Instalación y Ejecución

Sigue estos pasos para poner en marcha toda la aplicación. **Necesitarás dos terminales de WSL abiertas simultáneamente.**

### 1. Clonar el Repositorio

Primero, clona el proyecto desde GitHub a tu máquina local.

```bash
git clone https://github.com/krls2302/parking.git
cd parking/

## 2. Configurar y Ejecutar el Backend (Terminal 1)

# Navega a la carpeta del backend
cd backend/

# Crea un entorno virtual
python3.11 -m venv venv

# Activa el entorno virtual
source venv/bin/activate

# Instala las dependencias de Python
pip install -r requirements.txt

# IMPORTANTE: Si existe una base de datos de pruebas anteriores, bórrala para empezar de cero
rm -f parqueadero.db

# Ejecuta el servidor de la API
uvicorn app.main:app --reload

## 3. Configurar y Ejecutar el Frontend (Terminal 2)
Abre una nueva terminal de WSL. No cierres la primera.
code
Bash
# Navega a la carpeta raíz del proyecto y luego a la del frontend
cd /ruta/a/tu/proyecto/parking/frontend/parqueadero-ui/

# Instala las dependencias de Node.js (esto puede tardar unos minutos)
npm install

# Ejecuta el servidor de desarrollo de Angular
ng serve -o