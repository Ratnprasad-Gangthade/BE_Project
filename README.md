1# Shipping Management System

A comprehensive system for managing ship assignments, oil contracts, and penalty calculations.

## Project Structure

```
├── app/
│   ├── api/
│   ├── models/
│   ├── database/
│   └── services/
├── main.py
├── requirements.txt
└── .env
```

## Setup Instructions

1. Create a PostgreSQL database named 'shipping_management'

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Configure environment variables in .env file:
- DATABASE_URL
- WEATHER_API_KEY
- PORT_API_KEY
- SECRET_KEY
- ALGORITHM

4. Run the application:
```bash
uvicorn main:app --reload
```

5. Access the API documentation at: http://localhost:8000/docs

## Features

1. User Inputs
   - Contract PDF processing
   - Oil dataset management
   - Ship dataset management

2. PostgreSQL Database
   - Penalty reports
   - Ship assignment logs
   - Oil labeled dataset
   - Ship dataset

3. Ship Assignment
   - Ship agent negotiation
   - Oil agent negotiation
   - Assignment optimization

4. Contract Analysis and Penalty
   - Weather API integration
   - Port API integration
   - Penalty calculation

5. Streamlit Dashboard
   - Ship data visualization
   - Oil data visualization
   - Shipping logs
   - Penalty reports

## API Endpoints

- `/api/v1/ships/` - Ship management
- `/api/v1/oil/` - Oil management
- `/api/v1/contracts/` - Contract management
- `/api/v1/penalties/` - Penalty management

## Technology Stack

- Backend: FastAPI
- Database: PostgreSQL
- ORM: SQLAlchemy
- Frontend: Streamlit
- Task Queue: Celery
- Cache: Redis
