# BharatSkill Copilot - Backend API

A comprehensive FastAPI-based backend for the BharatSkill Copilot AI learning platform. This system provides personalized learning experiences, AI-powered chat assistance, and intelligent recommendations for students and professionals.

## Features

### Core Components

1. **Authentication & User Management**
   - Secure JWT-based authentication
   - User profiles with language preferences
   - Password hashing with bcrypt
   - Role-based access control

2. **AI Chat Interface**
   - Multi-turn conversations with context awareness
   - Integration with OpenAI GPT models
   - Conversation history and management
   - Support for multiple conversation types (general, coding, exam prep, career guidance)

3. **Knowledge Base & RAG System**
   - Document indexing with embeddings
   - Retrieval-Augmented Generation (RAG)
   - Semantic search capabilities
   - Multi-language support (English & Hindi)

4. **Personalization Engine**
   - User behavior analysis
   - Adaptive learning recommendations
   - Collaborative filtering
   - Progress tracking and completion time prediction

5. **Analytics & Tracking**
   - User learning analytics
   - Cohort analytics
   - Lesson completion tracking
   - Performance metrics

## Tech Stack

- **Framework**: FastAPI
- **Database**: PostgreSQL with SQLAlchemy ORM
- **AI/ML**: OpenAI API, LangChain, ChromaDB
- **Authentication**: JWT with python-jose
- **Data Processing**: pandas, scikit-learn, numpy

## Project Structure

```
backend/
├── main.py                          # Application entry point
├── requirements.txt                 # Python dependencies
├── Dockerfile                       # Docker configuration
├── docker-compose.yml              # Multi-container setup
├── .env.example                    # Environment variables template
├── app/
│   ├── __init__.py
│   ├── config.py                   # Configuration settings
│   ├── database.py                 # Database setup
│   ├── models/                     # SQLAlchemy models
│   │   ├── user.py                # User model
│   │   ├── chat.py                # Chat models
│   │   ├── document.py            # Document models
│   │   └── profile.py             # User profile models
│   ├── schemas/                    # Pydantic schemas
│   │   ├── user.py
│   │   ├── chat.py
│   │   ├── rag.py
│   │   └── common.py
│   ├── api/
│   │   ├── routes/                 # API endpoints
│   │   │   ├── auth.py            # Authentication endpoints
│   │   │   ├── chat.py            # Chat endpoints
│   │   │   ├── courses.py         # Course endpoints
│   │   │   ├── users.py           # User endpoints
│   │   │   ├── recommendations.py # Recommendation endpoints
│   │   │   └── analytics.py       # Analytics endpoints
│   │   └── error_handlers.py      # Error handling
│   ├── core/
│   │   ├── security.py            # JWT and password utilities
│   │   ├── dependencies.py        # Dependency injection
│   │   └── rate_limiter.py        # Rate limiting
│   ├── middleware/
│   │   └── request_logging.py     # Request logging and API gateway
│   └── services/
│       ├── llm/                    # LLM integration
│       │   ├── base.py            # Base provider class
│       │   ├── openai_provider.py # OpenAI implementation
│       │   ├── service.py         # LLM service
│       │   └── prompts.py         # System prompts
│       ├── rag/                    # RAG system
│       │   └── retriever.py       # Document retrieval
│       ├── chat/
│       │   └── manager.py         # Chat management
│       ├── ml/
│       │   └── personalization.py # Personalization engine
│       └── analytics/
│           └── tracker.py         # Analytics tracking
```

## Installation

### Prerequisites
- Python 3.11+
- PostgreSQL 13+
- OpenAI API key

### Setup

1. **Clone the repository**
```bash
cd backend
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Set up environment variables**
```bash
cp .env.example .env
# Edit .env with your configuration
```

5. **Initialize database**
```bash
python -c "from app.database import init_db; init_db()"
```

6. **Run the application**
```bash
python run.sh
# Or directly:
uvicorn main:app --reload
```

## Docker Setup

1. **Build and run with Docker Compose**
```bash
docker-compose up -d
```

2. **Access the API**
- API: http://localhost:8000
- Docs: http://localhost:8000/api/docs
- Health check: http://localhost:8000/health

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login user
- `GET /api/auth/me` - Get current user
- `POST /api/auth/change-password` - Change password

### Chat
- `GET /api/chat/conversations` - List conversations
- `POST /api/chat/conversations` - Create conversation
- `GET /api/chat/{conversation_id}/messages` - Get messages
- `POST /api/chat/{conversation_id}/message` - Send message
- `DELETE /api/chat/{conversation_id}` - Delete conversation

### Courses
- `GET /api/courses/` - List courses
- `GET /api/courses/{course_id}` - Get course details
- `POST /api/courses/{course_id}/progress` - Update progress

### Users
- `GET /api/users/profile` - Get user profile
- `PUT /api/users/profile` - Update profile

### Recommendations
- `GET /api/recommendations/suggestions` - Get recommendations
- `GET /api/recommendations/behavior-analysis` - Analyze behavior
- `POST /api/recommendations/track-completion` - Track completion

### Analytics
- `GET /api/analytics/user/summary` - User analytics
- `GET /api/analytics/cohort` - Cohort analytics

## Environment Variables

```env
# Database
DATABASE_URL=postgresql://user:password@localhost:5432/bharatskill

# Security
SECRET_KEY=your-secret-key-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# LLM Configuration
OPENAI_API_KEY=sk-your-openai-key
GOOGLE_API_KEY=your-google-api-key
LLM_MODEL=gpt-3.5-turbo
TEMPERATURE=0.7
MAX_TOKENS=2048
EMBEDDING_MODEL=text-embedding-3-small

# Server
DEBUG=False
BACKEND_URL=http://localhost:8000
FRONTEND_URL=http://localhost:3000

# API Configuration
API_GATEWAY_SECRET=your-api-gateway-secret
MAX_CHAT_HISTORY=50
```

## Key Features Explained

### RAG (Retrieval-Augmented Generation)
The system uses embeddings to retrieve relevant documents and context before generating responses, ensuring accurate and sourced information.

### Personalization
- Analyzes user learning patterns
- Generates tailored recommendations
- Predicts optimal learning paths
- Uses collaborative filtering for better suggestions

### Multi-language Support
- Full support for English and Hindi
- Context-aware language switching
- Localized system prompts

### Rate Limiting
Simple in-memory rate limiter prevents abuse (configurable per user/IP).

## Database Schema

The system uses the following main tables:
- `users` - User accounts and preferences
- `conversations` - Chat conversations
- `messages` - Chat messages
- `documents` - Knowledge base documents
- `knowledge_base` - QA pairs for quick reference
- `user_profiles` - User learning profiles
- `user_progress` - Progress tracking
- `recommendations` - Generated recommendations

## Performance Considerations

- Database indexes on frequently queried fields
- Caching of embeddings and recommendations
- Pagination for large result sets
- Rate limiting to prevent abuse
- Async operations for better concurrency

## Testing

```bash
pytest tests/
# With coverage:
pytest --cov=app tests/
```

## Deployment

### Production Checklist
- [ ] Set strong SECRET_KEY
- [ ] Use strong database password
- [ ] Enable HTTPS
- [ ] Set DEBUG=False
- [ ] Configure proper CORS origins
- [ ] Set up monitoring and logging
- [ ] Use environment-specific configurations
- [ ] Set up database backups
- [ ] Configure rate limiting limits
- [ ] Set up API key rotation

### Deployment Options
- Heroku
- AWS ECS/Fargate
- Google Cloud Run
- DigitalOcean App Platform
- Self-hosted with Docker

## API Documentation

Once running, visit `/api/docs` for interactive Swagger documentation or `/api/redoc` for ReDoc documentation.

## Contributing

1. Create a feature branch
2. Make your changes
3. Write tests
4. Submit a pull request

## License

MIT License - See LICENSE file for details

## Support

For issues, questions, or suggestions, please open an issue on GitHub.

## Changelog

### v1.0.0
- Initial release
- Core authentication and user management
- AI chat with OpenAI integration
- RAG system for knowledge base
- Personalization engine
- Analytics and tracking
- Multi-language support
