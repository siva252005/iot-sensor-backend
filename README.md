
# IoT Sensor Event Management API

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-D71F00?style=for-the-badge&logo=sqlalchemy&logoColor=white)
![Pydantic](https://img.shields.io/badge/Pydantic-E92063?style=for-the-badge&logo=pydantic&logoColor=white)

## Project Overview

The IoT Sensor Event Management API is a RESTful backend application designed to collect, store, retrieve and update IoT sensor events.

The application handles sensor information such as device ID, event timestamp, geographical coordinates, temperature and humidity. It uses FastAPI for API development, SQLAlchemy for database operations and SQLite for persistent data storage.

## Features

- Create and store IoT sensor events.
- Retrieve sensor events using device ID.
- Update existing events using event ID.
- Request validation using Pydantic.
- Geolocation and humidity validation.
- Automatic database table creation.
- Database session management.
- HTTP exception handling.
- Interactive API documentation using Swagger UI.

## Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Backend programming |
| FastAPI | REST API development |
| SQLAlchemy | Object Relational Mapping (ORM) |
| SQLite | Database storage |
| Pydantic | Data validation |
| Uvicorn | ASGI web server |
| Swagger UI | API documentation and testing |
| Git & GitHub | Version control |

## System Architecture

```mermaid
flowchart TD
    A[IoT Device / API Client] --> B[FastAPI REST API]
    B --> C[Pydantic Data Validation]
    C --> D[Event Processing]
    D --> E[SQLAlchemy ORM]
    E --> F[(SQLite Database)]
    F --> E
    E --> G[JSON Response]
    G --> A
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/events` | Create a new sensor event |
| GET | `/events/{device_id}` | Retrieve events by device ID |
| PUT | `/events/{event_id}` | Update an existing sensor event |

## Sample API Request

### Create a Sensor Event

**POST** `/events`

```json
{
  "device_id": "SENSOR_001",
  "event_time": "2026-12-15T10:30:00",
  "geolocation": {
    "latitude": 11.0168,
    "longitude": 76.9558
  },
  "temperature": 28.5,
  "humidity": 65.2
}
```

### Sample Response

**Status Code:** `201 Created`

```json
{
  "message": "Event stored successfully",
  "event": {
    "id": 1,
    "device_id": "SENSOR_001",
    "event_time": "2026-12-15T10:30:00",
    "latitude": 11.0168,
    "longitude": 76.9558,
    "temperature": 28.5,
    "humidity": 65.2
  }
}
```

### Retrieve Sensor Events

**GET** `/events/SENSOR_001`

Returns sensor events associated with the specified device.

### Update a Sensor Event

**PUT** `/events/1`

Updates an existing sensor event using its unique event ID. The request body follows the same structure as the create event request.

## Data Validation

| Field | Data Type | Validation |
|-------|-----------|------------|
| device_id | String | Must not be empty |
| event_time | Datetime | Valid date and time |
| latitude | Float | -90 to 90 |
| longitude | Float | -180 to 180 |
| temperature | Float | Valid numeric value |
| humidity | Float | 0 to 100 |

## HTTP Status Codes

| Status Code | Description |
|-------------|-------------|
| 200 OK | Successful retrieval or update |
| 201 Created | Event created successfully |
| 404 Not Found | Event does not exist during update |
| 422 Unprocessable Entity | Invalid request data |

## Project Structure

```text
iot-sensor-backend/
│
├── main.py            # FastAPI application and endpoints
├── database.py        # Database configuration and sessions
├── models.py          # SQLAlchemy database models
├── schemas.py         # Pydantic validation schemas
├── requirements.txt   # Project dependencies
├── .gitignore         # Git exclusion rules
└── README.md          # Project documentation
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/siva252005/iot-sensor-backend.git
cd iot-sensor-backend
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

Linux / macOS:

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Application

```bash
uvicorn main:app --reload
```

The application will run at:

http://127.0.0.1:8000

## API Documentation and Testing

FastAPI provides automatically generated interactive API documentation.

| Documentation | URL |
|---------------|-----|
| Swagger UI | http://127.0.0.1:8000/docs |
| ReDoc | http://127.0.0.1:8000/redoc |

Use Swagger UI to create, retrieve and update sensor events directly from your browser.

## Database

The application uses SQLite as its database and SQLAlchemy for database operations.

The database file `iot_events.db` is automatically generated when the application starts.

The local database, virtual environment and Python cache files are excluded from version control using `.gitignore`.

## Key Concepts Demonstrated

- RESTful API development
- Backend application architecture
- Create, Read and Update operations
- Object Relational Mapping
- Database session management
- JSON request and response handling
- Dependency injection
- Input validation
- Exception handling
- Git version control

## Future Enhancements

- DELETE endpoint for sensor events.
- JWT-based authentication and authorization.
- PostgreSQL or MySQL integration.
- Sensor data filtering and pagination.
- Automated API testing using Pytest.
- Docker containerization.
- AWS cloud deployment.
- Real-time IoT monitoring dashboard.

## Author

**Siva S**

B.Tech - Artificial Intelligence and Data Science

Aspiring Software Development Engineer | Python Backend Developer

[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/siva252005)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/sivasivakumar252005)
[![Portfolio](https://img.shields.io/badge/Portfolio-000000?style=for-the-badge&logo=googlechrome&logoColor=white)](https://siva252005.github.io/siva-portfolio)

---

If you find this project useful, consider giving the repository a star.
