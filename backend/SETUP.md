# PGMT Backend - Setup Instructions

## Local Development

### 1. Create Virtual Environment
```bash
python -m venv venv
```

### 2. Activate Virtual Environment

**Windows:**
```bash
venv\Scripts\activate
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run Server
```bash
uvicorn main:app --reload
```

Server runs on: `http://localhost:8000`

## Database

SQLite database is created automatically in the project root as `pgmt.db`.

### Create Admin User (via API)

Send POST request to `/api/auth/login`:
```json
{
  "phone": "9999999999",
  "name": "Admin",
  "aadhar": "123456789012"
}
```

Then manually update the user in database to set `is_admin=true`.

## API Documentation

Visit `http://localhost:8000/docs` for Swagger UI documentation of all endpoints.

## Deployment

### On Render.com (Free)

1. Push to GitHub
2. Create Web Service on Render
3. Connect your GitHub repo
4. Build: `pip install -r requirements.txt`
5. Start: `uvicorn main:app --host 0.0.0.0 --port $PORT`

### On Railway.app (Free)

1. Connect GitHub repo
2. Railway auto-detects Python
3. Set PORT env variable
4. Deploy!

## Environment Variables

- `PORT`: Automatically set by platform (default 8000 locally)

## Database Schema

### Users Table
- id (primary key)
- name
- phone (unique)
- aadhar (unique)
- is_admin
- created_at

### Meals Table
- id (primary key)
- user_id
- meal_type (breakfast/lunch/dinner)
- date
- is_eating
- veg_non_veg (veg/non_veg/none)
- created_at

### Service Requests Table
- id (primary key)
- user_id
- issue
- status (Pending/Fixed)
- created_at
- resolved_at

## Testing

You can test the API using the included Swagger UI at `/docs` after running the server.
