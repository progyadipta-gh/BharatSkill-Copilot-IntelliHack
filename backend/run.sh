#!/bin/bash

# Load environment variables
if [ -f .env ]; then
    export $(cat .env | xargs)
fi

# Initialize database
python -c "from app.database import init_db; init_db()"

# Run the application
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
