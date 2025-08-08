# Healthcare Backend API

A Django REST Framework backend for healthcare management with JWT authentication and PostgreSQL.

## Features
- User registration and login (JWT)
- Patient management (CRUD)
- Doctor management (CRUD)
- Patient-Doctor mapping (assign, list, remove)
- PostgreSQL database
- Environment variable configuration

## API Endpoints

# Healthcare Backend API

This project is a backend system for healthcare management built with Django REST Framework and PostgreSQL. It provides secure user authentication and CRUD operations for patients, doctors, and patient-doctor mappings.

## Features
- User registration and login (JWT)
- Patient management
- Doctor management
- Patient-Doctor mapping


## Setup
1. Clone the repository and navigate to the project folder.
2. Create and activate a virtual environment:
   ```sh
   python -m venv .venv
   .venv\Scripts\activate  # Windows
   source .venv/bin/activate  # Linux/WSL
   ```
3. Install dependencies:
   ```sh
   pip install -r requirements.txt
   ```
4. Set up PostgreSQL:
   Run these commands in your PostgreSQL shell:
   ```sql
   sudo -u postgres psql
   CREATE DATABASE your-database-name;
   CREATE USER your-database-user WITH PASSWORD 'your-database-password';
   GRANT ALL PRIVILEGES ON DATABASE your-database-name TO your-database-user;
   \c your-database-name
   GRANT ALL PRIVILEGES ON SCHEMA public TO your-database-user;
   ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT ALL ON TABLES TO your-database-user;
   ```
5. Set up your environment variables in a `.env` file:
   ```
   SECRET_KEY=your-secret-key-here
   DEBUG=your-debug-flag
   ALLOWED_HOSTS=your-allowed-hosts
   DB_NAME=your-database-name
   DB_USER=your-database-user
   DB_PASSWORD=your-database-password
   DB_HOST=your-database-host
   DB_PORT=your-database-port
   ```
6. Run migrations:
   ```sh
   python manage.py migrate
   ```
7. Start the server:
   ```sh
   python manage.py runserver
   ```


## API Endpoints

### Authentication
- `POST /api/auth/register/` — Register a new user
   **Parameters:**
   - `username` (string, required)
   - `email` (string, required)
   - `password` (string, required)
   - `name` (string, required)
- `POST /api/auth/login/` — Log in and obtain JWT tokens
   **Parameters:**
   - `username` (string, required)
   - `password` (string, required)

### Patient Management (Authenticated)
- `POST /api/patients/` — Add a new patient
   **Parameters:**
   - `name` (string, required)
   - `age` (integer, required)
   - `gender` (string, required)
- `PUT /api/patients/<id>/` — Update patient details
   **Parameters:**
   - `name` (string, required)
   - `age` (integer, required)
   - `gender` (string, required)

### Doctor Management
- `POST /api/doctors/` — Add a new doctor (Authenticated)
   **Parameters:**
   - `name` (string, required)
   - `specialization` (string, required)
- `PUT /api/doctors/<id>/` — Update doctor details (Authenticated)
   **Parameters:**
   - `name` (string, required)
   - `specialization` (string, required)

### Patient-Doctor Mapping (Authenticated)
- `POST /api/mappings/` — Assign a doctor to a patient
   **Parameters:**
   - `patient` (integer, required, patient ID)
   - `doctor` (integer, required, doctor ID)
- `GET /api/mappings/patient/<patient_id>/` — List all mappings for a specific patient
   **Parameters:**
   - `patient_id` (integer, required, in URL)
- `DELETE /api/mappings/<id>/` — Remove a doctor from a patient
   **Parameters:**
   - `id` (integer, required, in URL)

## Authentication
Use the JWT `access` token in the `Authorization: Bearer <token>` header for all authenticated endpoints.

## PostgreSQL Setup
Run these commands in your PostgreSQL shell:

```sql
sudo -u postgres psql
CREATE DATABASE your-database-name;
CREATE USER your-database-user WITH PASSWORD 'your-database-password';
GRANT ALL PRIVILEGES ON DATABASE your-database-name TO your-database-user;
\c your-database-name
GRANT ALL PRIVILEGES ON SCHEMA public TO your-database-user;

ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT ALL ON TABLES TO your-database-user;
```

## License
This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.