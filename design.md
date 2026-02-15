# Design Document: BharatSkill Copilot Platform

## Overview

BharatSkill Copilot is a full-stack AI-powered learning assistant platform built with Next.js (frontend), FastAPI (backend), PostgreSQL (database), and local LLM integration (Ollama/OpenAI). The architecture follows a microservices-inspired pattern with clear separation between presentation, business logic, and data layers.

The system leverages Retrieval-Augmented Generation (RAG) to provide contextually accurate educational responses by combining vector-based document search with large language model generation. The platform supports multilingual interactions (English/Hindi), personalized learning paths, career guidance, exam preparation, and coding assistance.

### Key Design Principles

1. **Modularity**: Services are loosely coupled and independently testable
2. **Scalability**: Stateless API design enables horizontal scaling
3. **Personalization**: User profiles drive adaptive content delivery
4. **Offline-First**: Progressive enhancement with local caching
5. **Security**: Defense-in-depth with authentication, rate limiting, and encryption
6. **Accessibility**: Responsive design supporting multiple devices and assistive technologies

## Architecture

### System Architecture Diagram

```mermaid
graph TB
    subgraph "Frontend Layer"
        UI[Next.js UI]
        Store[Client State Management]
        Cache[Local Cache/IndexedDB]
    end
    
    subgraph "API Gateway"
        Gateway[FastAPI Gateway]
        Auth[Auth Middleware]
        RateLimit[Rate Limiter]
        CORS[CORS Handler]
    end
    
    subgraph "Business Logic Layer"
        ChatMgr[Chat Manager]
        UserSvc[User Service]
        AnalyticsSvc[Analytics Service]
        CareerSvc[Career Advisor]
        CourseSvc[Course Service]
    end
    
    subgraph "AI Services Layer"
        LLM[LLM Provider]
        RAG[RAG Service]
        Embed[Embedding Service]
        CodeAsst[Code Assistant]
    end
    
    subgraph "Data Layer"
        DB[(PostgreSQL)]
        VectorDB[(Vector Store)]
        FileStore[Document Storage]
    end
    
    UI --> Gateway
    Store --> Cache
    Gateway --> Auth
    Auth --> RateLimit
    RateLimit --> CORS
    CORS --> ChatMgr
    CORS --> UserSvc
    CORS --> AnalyticsSvc
    CORS --> CareerSvc
    CORS --> CourseSvc
    
    ChatMgr --> LLM
    ChatMgr --> RAG
    CareerSvc --> LLM
    CodeAsst --> LLM
    
    RAG --> Embed
    RAG --> VectorDB
    Embed --> VectorDB
    
    ChatMgr --> DB
    UserSvc --> DB
    AnalyticsSvc --> DB
    CareerSvc --> DB
    CourseSvc --> DB
    
    RAG --> FileStore
```

### Technology Stack

**Frontend:**
- Next.js 14+ (App Router)
- React 18+
- TypeScript
- Tailwind CSS
- Zustand (state management)
- React Query (server state)
- IndexedDB (offline storage)

**Backend:**
- FastAPI (Python 3.11+)
- Pydantic (data validation)
- SQLAlchemy (ORM)
- Alembic (migrations)
- Python-Jose (JWT)
- Passlib (password hashing)

**AI/ML:**
- Ollama (local LLM hosting)
- OpenAI API (fallback/production)
- LangChain (LLM orchestration)
- Sentence Transformers (embeddings)
- FAISS or Chroma (vector database)

**Database:**
- PostgreSQL 15+ (primary database)
- pgvector extension (vector similarity search)

**Infrastructure:**
- Docker (containerization)
- AWS EC2/ECS (compute)
- AWS RDS (managed PostgreSQL)
- AWS S3 (document storage)
- Nginx (reverse proxy)

## Components and Interfaces

### Frontend Components

#### 1. Authentication Components

**LoginForm**
```typescript
interface LoginFormProps {
  onSuccess: (token: string) => void;
  onError: (error: string) => void;
}

interface LoginCredentials {
  email: string;
  password: string;
}
```

**SignupForm**
```typescript
interface SignupFormProps {
  onSuccess: (user: User) => void;
  onError: (error: string) => void;
}

interface SignupData {
  name: string;
  email: string;
  password: string;
  gradeLevel: string;
  languagePreference: 'en' | 'hi';
}
```

#### 2. Chat Interface Components

**ChatWindow**
```typescript
interface ChatWindowProps {
  sessionId: string;
  messages: Message[];
  onSendMessage: (content: string) => Promise<void>;
  isLoading: boolean;
}

interface Message {
  id: string;
  role: 'user' | 'assistant';
  content: string;
  timestamp: Date;
  metadata?: {
    sources?: DocumentReference[];
    language?: string;
  };
}
```

**ChatInput**
```typescript
interface ChatInputProps {
  onSubmit: (message: string) => void;
  disabled: boolean;
  placeholder: string;
  maxLength: number;
}
```

**ConversationHistory**
```typescript
interface ConversationHistoryProps {
  sessions: ChatSession[];
  onSelectSession: (sessionId: string) => void;
  onDeleteSession: (sessionId: string) => void;
}

interface ChatSession {
  id: string;
  title: string;
  lastMessage: string;
  timestamp: Date;
  messageCount: number;
}
```

#### 3. Dashboard Components

**ProgressDashboard**
```typescript
interface ProgressDashboardProps {
  userId: string;
  timeRange: 'week' | 'month' | 'all';
}

interface ProgressMetrics {
  totalSessions: number;
  totalMinutes: number;
  topicsExplored: string[];
  learningStreak: number;
  weeklyActivity: ActivityData[];
}
```

**LearningPathView**
```typescript
interface LearningPathViewProps {
  pathId: string;
  milestones: Milestone[];
  currentProgress: number;
}

interface Milestone {
  id: string;
  title: string;
  description: string;
  completed: boolean;
  order: number;
  estimatedHours: number;
}
```

#### 4. Course and Career Components

**CourseRecommendations**
```typescript
interface CourseRecommendationsProps {
  userId: string;
  limit: number;
}

interface CourseRecommendation {
  id: string;
  title: string;
  description: string;
  provider: string;
  duration: string;
  relevanceScore: number;
  skillsGained: string[];
}
```

**CareerGuidance**
```typescript
interface CareerGuidanceProps {
  userProfile: LearningProfile;
}

interface CareerPath {
  title: string;
  description: string;
  requiredSkills: string[];
  averageSalary: string;
  demandLevel: 'high' | 'medium' | 'low';
  learningRoadmap: RoadmapStep[];
}
```

### Backend API Endpoints

#### Authentication API

```python
POST /api/auth/signup
Request:
{
  "name": str,
  "email": str,
  "password": str,
  "grade_level": str,
  "language_preference": str
}
Response:
{
  "user_id": str,
  "email": str,
  "access_token": str,
  "token_type": "bearer"
}

POST /api/auth/login
Request:
{
  "email": str,
  "password": str
}
Response:
{
  "access_token": str,
  "token_type": "bearer",
  "user": UserProfile
}

GET /api/auth/me
Headers: Authorization: Bearer <token>
Response: UserProfile
```

#### Chat API

```python
POST /api/chat/message
Headers: Authorization: Bearer <token>
Request:
{
  "session_id": str | null,
  "message": str,
  "mode": "general" | "exam" | "coding",
  "language": "en" | "hi"
}
Response:
{
  "session_id": str,
  "message_id": str,
  "response": str,
  "sources": List[DocumentReference],
  "timestamp": datetime
}

GET /api/chat/sessions
Headers: Authorization: Bearer <token>
Query: ?limit=50&offset=0
Response:
{
  "sessions": List[ChatSession],
  "total": int
}

GET /api/chat/sessions/{session_id}
Headers: Authorization: Bearer <token>
Response:
{
  "session_id": str,
  "messages": List[Message],
  "created_at": datetime,
  "updated_at": datetime
}

DELETE /api/chat/sessions/{session_id}
Headers: Authorization: Bearer <token>
Response: 204 No Content
```

#### User Profile API

```python
GET /api/users/profile
Headers: Authorization: Bearer <token>
Response: LearningProfile

PUT /api/users/profile
Headers: Authorization: Bearer <token>
Request:
{
  "skill_level": str,
  "learning_goals": List[str],
  "language_preference": str,
  "interests": List[str]
}
Response: LearningProfile

GET /api/users/progress
Headers: Authorization: Bearer <token>
Response: ProgressMetrics
```

#### Recommendations API

```python
GET /api/recommendations/courses
Headers: Authorization: Bearer <token>
Query: ?limit=10
Response:
{
  "courses": List[CourseRecommendation]
}

GET /api/recommendations/career
Headers: Authorization: Bearer <token>
Response:
{
  "career_paths": List[CareerPath]
}

GET /api/recommendations/learning-path
Headers: Authorization: Bearer <token>
Query: ?goal=<goal_name>
Response:
{
  "path_id": str,
  "milestones": List[Milestone]
}
```

#### Analytics API

```python
GET /api/analytics/dashboard
Headers: Authorization: Bearer <token>
Query: ?time_range=week
Response: ProgressMetrics

POST /api/analytics/track-event
Headers: Authorization: Bearer <token>
Request:
{
  "event_type": str,
  "event_data": dict,
  "timestamp": datetime
}
Response: 201 Created
```

### Backend Services

#### 1. Chat Manager Service

```python
class ChatManager:
    def __init__(
        self,
        llm_provider: LLMProvider,
        rag_service: RAGService,
        db_session: Session
    ):
        pass
    
    async def process_message(
        self,
        user_id: str,
        session_id: str | None,
        message: str,
        mode: ChatMode,
        language: str
    ) -> ChatResponse:
        """
        Process user message and generate AI response.
        
        Steps:
        1. Create or retrieve session
        2. Query RAG service for relevant context
        3. Build prompt with context and conversation history
        4. Generate response using LLM provider
        5. Store message and response in database
        6. Return formatted response
        """
        pass
    
    async def get_session_history(
        self,
        user_id: str,
        session_id: str
    ) -> List[Message]:
        """Retrieve all messages for a session."""
        pass
    
    async def delete_session(
        self,
        user_id: str,
        session_id: str
    ) -> bool:
        """Delete a chat session and all its messages."""
        pass
    
    def _build_prompt(
        self,
        message: str,
        context: List[Document],
        history: List[Message],
        mode: ChatMode,
        user_profile: LearningProfile
    ) -> str:
        """
        Build LLM prompt with context, history, and mode-specific instructions.
        """
        pass
```

#### 2. RAG Service

```python
class RAGService:
    def __init__(
        self,
        embedding_service: EmbeddingService,
        vector_store: VectorStore
    ):
        pass
    
    async def retrieve_context(
        self,
        query: str,
        top_k: int = 5,
        similarity_threshold: float = 0.7,
        filters: dict | None = None
    ) -> List[Document]:
        """
        Retrieve relevant documents from knowledge base.
        
        Steps:
        1. Generate query embedding
        2. Search vector store for similar documents
        3. Filter by similarity threshold
        4. Apply metadata filters (grade level, subject, etc.)
        5. Return top-k documents
        """
        pass
    
    async def index_document(
        self,
        content: str,
        metadata: DocumentMetadata
    ) -> str:
        """
        Index a new document into the knowledge base.
        
        Steps:
        1. Chunk document into manageable pieces
        2. Generate embeddings for each chunk
        3. Store embeddings with metadata in vector store
        4. Return document ID
        """
        pass
    
    async def search_documents(
        self,
        query: str,
        filters: dict | None = None
    ) -> List[DocumentSearchResult]:
        """Semantic search across knowledge base."""
        pass
```

#### 3. LLM Provider Service

```python
class LLMProvider:
    def __init__(
        self,
        model_name: str,
        temperature: float = 0.7,
        max_tokens: int = 2048
    ):
        pass
    
    async def generate(
        self,
        prompt: str,
        system_message: str | None = None,
        temperature: float | None = None
    ) -> str:
        """
        Generate text completion from LLM.
        
        Supports both Ollama (local) and OpenAI (cloud) providers.
        """
        pass
    
    async def generate_streaming(
        self,
        prompt: str,
        system_message: str | None = None
    ) -> AsyncIterator[str]:
        """Generate streaming response for real-time UI updates."""
        pass
    
    def count_tokens(self, text: str) -> int:
        """Count tokens in text for context window management."""
        pass
```

#### 4. Embedding Service

```python
class EmbeddingService:
    def __init__(self, model_name: str = "text-embedding-3-small"):
        pass
    
    async def embed_text(self, text: str) -> List[float]:
        """Generate embedding vector for text."""
        pass
    
    async def embed_batch(self, texts: List[str]) -> List[List[float]]:
        """Generate embeddings for multiple texts efficiently."""
        pass
    
    def get_embedding_dimension(self) -> int:
        """Return dimension of embedding vectors."""
        pass
```

#### 5. Career Advisor Service

```python
class CareerAdvisor:
    def __init__(
        self,
        llm_provider: LLMProvider,
        db_session: Session
    ):
        pass
    
    async def get_career_recommendations(
        self,
        user_profile: LearningProfile
    ) -> List[CareerPath]:
        """
        Generate personalized career recommendations.
        
        Steps:
        1. Analyze user's skills, interests, and goals
        2. Query career database for matching paths
        3. Use LLM to generate personalized descriptions
        4. Rank by relevance to user profile
        5. Return top recommendations
        """
        pass
    
    async def generate_learning_roadmap(
        self,
        career_goal: str,
        current_skills: List[str]
    ) -> List[RoadmapStep]:
        """Generate step-by-step learning roadmap for career goal."""
        pass
```

#### 6. Analytics Tracker Service

```python
class AnalyticsTracker:
    def __init__(self, db_session: Session):
        pass
    
    async def track_event(
        self,
        user_id: str,
        event_type: str,
        event_data: dict
    ) -> None:
        """Record user interaction event."""
        pass
    
    async def get_user_metrics(
        self,
        user_id: str,
        time_range: str = "week"
    ) -> ProgressMetrics:
        """
        Calculate user progress metrics.
        
        Metrics include:
        - Total sessions and duration
        - Topics explored
        - Learning streaks
        - Activity patterns
        - Knowledge gaps
        """
        pass
    
    async def identify_knowledge_gaps(
        self,
        user_id: str
    ) -> List[str]:
        """Analyze conversation history to identify struggling topics."""
        pass
```

#### 7. Code Assistant Service

```python
class CodeAssistant:
    def __init__(self, llm_provider: LLMProvider):
        pass
    
    async def review_code(
        self,
        code: str,
        language: str
    ) -> CodeReview:
        """
        Analyze code and provide feedback.
        
        Returns:
        - Correctness assessment
        - Style suggestions
        - Performance tips
        - Security concerns
        """
        pass
    
    async def debug_code(
        self,
        code: str,
        error_message: str,
        language: str
    ) -> DebugSuggestion:
        """Identify bugs and suggest fixes."""
        pass
    
    async def explain_code(
        self,
        code: str,
        language: str,
        detail_level: str = "medium"
    ) -> str:
        """Generate step-by-step code explanation."""
        pass
```

## Data Models

### User and Profile Models

```python
class User(Base):
    __tablename__ = "users"
    
    id: str = Column(String, primary_key=True)
    email: str = Column(String, unique=True, nullable=False)
    hashed_password: str = Column(String, nullable=False)
    name: str = Column(String, nullable=False)
    created_at: datetime = Column(DateTime, default=datetime.utcnow)
    updated_at: datetime = Column(DateTime, onupdate=datetime.utcnow)
    is_active: bool = Column(Boolean, default=True)
    
    # Relationships
    profile: "LearningProfile" = relationship("LearningProfile", back_populates="user")
    sessions: List["ChatSession"] = relationship("ChatSession", back_populates="user")
    analytics: List["AnalyticsEvent"] = relationship("AnalyticsEvent", back_populates="user")

class LearningProfile(Base):
    __tablename__ = "learning_profiles"
    
    id: str = Column(String, primary_key=True)
    user_id: str = Column(String, ForeignKey("users.id"))
    grade_level: str = Column(String)
    skill_level: str = Column(String)  # beginner, intermediate, advanced
    language_preference: str = Column(String, default="en")
    learning_goals: List[str] = Column(JSON)
    interests: List[str] = Column(JSON)
    current_learning_paths: List[str] = Column(JSON)
    created_at: datetime = Column(DateTime, default=datetime.utcnow)
    updated_at: datetime = Column(DateTime, onupdate=datetime.utcnow)
    
    # Relationships
    user: "User" = relationship("User", back_populates="profile")
```

### Chat Models

```python
class ChatSession(Base):
    __tablename__ = "chat_sessions"
    
    id: str = Column(String, primary_key=True)
    user_id: str = Column(String, ForeignKey("users.id"))
    title: str = Column(String)
    mode: str = Column(String)  # general, exam, coding
    language: str = Column(String, default="en")
    created_at: datetime = Column(DateTime, default=datetime.utcnow)
    updated_at: datetime = Column(DateTime, onupdate=datetime.utcnow)
    
    # Relationships
    user: "User" = relationship("User", back_populates="sessions")
    messages: List["Message"] = relationship("Message", back_populates="session")

class Message(Base):
    __tablename__ = "messages"
    
    id: str = Column(String, primary_key=True)
    session_id: str = Column(String, ForeignKey("chat_sessions.id"))
    role: str = Column(String)  # user, assistant
    content: str = Column(Text)
    metadata: dict = Column(JSON)  # sources, language, etc.
    timestamp: datetime = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    session: "ChatSession" = relationship("ChatSession", back_populates="messages")
```

### Document and Knowledge Base Models

```python
class Document(Base):
    __tablename__ = "documents"
    
    id: str = Column(String, primary_key=True)
    title: str = Column(String)
    content: str = Column(Text)
    source: str = Column(String)
    document_type: str = Column(String)  # pdf, text, markdown
    subject: str = Column(String)
    grade_level: str = Column(String)
    language: str = Column(String, default="en")
    created_at: datetime = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    chunks: List["DocumentChunk"] = relationship("DocumentChunk", back_populates="document")

class DocumentChunk(Base):
    __tablename__ = "document_chunks"
    
    id: str = Column(String, primary_key=True)
    document_id: str = Column(String, ForeignKey("documents.id"))
    content: str = Column(Text)
    chunk_index: int = Column(Integer)
    embedding: List[float] = Column(Vector(1536))  # pgvector type
    metadata: dict = Column(JSON)
    
    # Relationships
    document: "Document" = relationship("Document", back_populates="chunks")
```

### Analytics Models

```python
class AnalyticsEvent(Base):
    __tablename__ = "analytics_events"
    
    id: str = Column(String, primary_key=True)
    user_id: str = Column(String, ForeignKey("users.id"))
    event_type: str = Column(String)  # session_start, message_sent, etc.
    event_data: dict = Column(JSON)
    timestamp: datetime = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    user: "User" = relationship("User", back_populates="analytics")

class ProgressSnapshot(Base):
    __tablename__ = "progress_snapshots"
    
    id: str = Column(String, primary_key=True)
    user_id: str = Column(String, ForeignKey("users.id"))
    total_sessions: int = Column(Integer, default=0)
    total_minutes: int = Column(Integer, default=0)
    topics_explored: List[str] = Column(JSON)
    learning_streak: int = Column(Integer, default=0)
    snapshot_date: date = Column(Date, default=date.today)
```

### Course and Career Models

```python
class Course(Base):
    __tablename__ = "courses"
    
    id: str = Column(String, primary_key=True)
    title: str = Column(String)
    description: str = Column(Text)
    provider: str = Column(String)
    duration: str = Column(String)
    level: str = Column(String)
    skills: List[str] = Column(JSON)
    language: str = Column(String, default="en")
    url: str = Column(String)
    created_at: datetime = Column(DateTime, default=datetime.utcnow)

class CareerPathTemplate(Base):
    __tablename__ = "career_paths"
    
    id: str = Column(String, primary_key=True)
    title: str = Column(String)
    description: str = Column(Text)
    required_skills: List[str] = Column(JSON)
    average_salary: str = Column(String)
    demand_level: str = Column(String)
    roadmap: List[dict] = Column(JSON)
    created_at: datetime = Column(DateTime, default=datetime.utcnow)
```

## Correctness Properties

*A property is a characteristic or behavior that should hold true across all valid executions of a system—essentially, a formal statement about what the system should do. Properties serve as the bridge between human-readable specifications and machine-verifiable correctness guarantees.*


### Property Reflection

After analyzing all acceptance criteria, I've identified several areas where properties can be consolidated:

**Consolidation Opportunities:**
1. Properties 1.1 and 1.6 both test database persistence - can be combined into a general persistence property
2. Properties 3.1, 3.3, and 3.6 all test session persistence and retrieval - can be combined into session round-trip property
3. Properties 5.1, 5.2, and 5.3 all test language handling - can be combined into comprehensive language support property
4. Properties 8.1, 8.2, 8.3, and 8.5 all test code assistant responses - can be combined into code assistance property
5. Properties 4.1 and 4.6 both test document embedding with metadata - can be combined

**Redundancy Elimination:**
- Property 2.3 (RAG retrieval) is subsumed by Property 4.2 (RAG search invocation)
- Property 6.1 (career recommendations) is similar to 6.4 (roadmap generation) - keep separate as they test different outputs
- Property 9.1 (analytics recording) covers the same ground as 7.4 (exam analytics) - consolidate

### Correctness Properties

Property 1: User registration creates complete account
*For any* valid user registration data (name, email, password, grade level, language preference), creating a user account should result in both a User record and an associated LearningProfile record being persisted in the database, and the password should be stored as a hash (not plaintext).
**Validates: Requirements 1.1, 1.5**

Property 2: Authentication token generation
*For any* registered user with valid credentials, authentication should generate a valid JWT token that can be used to access protected endpoints.
**Validates: Requirements 1.3**

Property 3: Profile updates persist correctly
*For any* user profile and any valid profile update (skill level, language preference, learning goals, interests), applying the update then retrieving the profile should reflect all changes.
**Validates: Requirements 1.6**

Property 4: Session persistence round-trip
*For any* chat session with messages, persisting the session to the database then retrieving it should return an equivalent session with all messages intact, associated with the correct user.
**Validates: Requirements 3.1, 3.3, 3.6**

Property 5: Session history ordering
*For any* user with multiple chat sessions, retrieving the session history should return sessions ordered by timestamp in descending order (most recent first).
**Validates: Requirements 3.2**

Property 6: Session deletion removes data
*For any* existing chat session, deleting it should result in the session no longer being retrievable from the database.
**Validates: Requirements 3.4**

Property 7: Session limit enforcement
*For any* user, the total number of stored chat sessions should never exceed 50, with oldest sessions being removed when the limit is reached.
**Validates: Requirements 3.5**

Property 8: Context window management
*For any* conversation that exceeds the maximum token limit, the Chat Manager should summarize or truncate older messages to fit within the context window while preserving recent messages.
**Validates: Requirements 2.4**

Property 9: Multilingual support consistency
*For any* chat session, if a user sends a message in a specific language (English or Hindi), the system should respond in the same language, and all messages within that session should maintain language consistency.
**Validates: Requirements 2.5, 5.1, 5.2, 5.3, 5.4**

Property 10: Document embedding with metadata
*For any* uploaded educational document, the embedding process should generate vector embeddings for the content and store them with complete metadata (source, topic, grade level, language).
**Validates: Requirements 4.1, 4.6**

Property 11: RAG semantic search invocation
*For any* user question, the RAG service should perform semantic search across the knowledge base and return documents ranked by similarity score.
**Validates: Requirements 2.3, 4.2, 12.1**

Property 12: RAG context inclusion threshold
*For any* RAG search results, only documents with similarity scores above 0.7 should be included in the LLM context for response generation.
**Validates: Requirements 4.3**

Property 13: Document format support
*For any* document in supported formats (PDF, text, markdown), the system should successfully parse, chunk, and embed the document into the knowledge base.
**Validates: Requirements 4.5**

Property 14: Search result ranking
*For any* search query with results, the returned documents should be ordered by relevance score in descending order.
**Validates: Requirements 12.2**

Property 15: Search result retrieval
*For any* search result, selecting it should return the complete document content.
**Validates: Requirements 12.3**

Property 16: Search filtering
*For any* search query with filters applied (subject, grade level, document type), all returned results should match the specified filter criteria.
**Validates: Requirements 12.4**

Property 17: Career recommendations generation
*For any* user learning profile, requesting career guidance should return a non-empty list of career path recommendations.
**Validates: Requirements 6.1**

Property 18: Course recommendation structure
*For any* course recommendation, it should include all required fields: course name, description, duration, relevance score, and skills gained.
**Validates: Requirements 6.3**

Property 19: Learning roadmap generation
*For any* career goal, the system should generate a structured learning roadmap with ordered milestones.
**Validates: Requirements 6.4**

Property 20: Recommendation adaptation
*For any* user, if their learning profile is updated significantly (skill level, interests, or goals change), the course and career recommendations should differ from the previous recommendations.
**Validates: Requirements 6.5**

Property 21: Exam type support
*For any* major Indian competitive exam type (JEE, NEET, UPSC, SSC, Banking), the system should recognize the exam type and generate appropriate practice questions.
**Validates: Requirements 7.5**

Property 22: Practice question generation
*For any* exam type, requesting practice questions should return a non-empty set of questions appropriate to that exam.
**Validates: Requirements 7.2**

Property 23: Answer evaluation
*For any* submitted answer to a practice question, the system should evaluate correctness and provide an explanation.
**Validates: Requirements 7.3**

Property 24: Exam analytics recording
*For any* exam preparation session, the analytics tracker should record topics covered, accuracy rates, time spent, and question count.
**Validates: Requirements 7.4, 9.1**

Property 25: Code assistance response
*For any* code submission in supported languages (Python, Java, C++, JavaScript), the code assistant should provide feedback, explanations with comments, or debugging suggestions as requested.
**Validates: Requirements 8.1, 8.2, 8.3, 8.4, 8.5**

Property 26: Learning session analytics
*For any* completed learning session, the analytics tracker should record session duration, topics discussed, and engagement metrics.
**Validates: Requirements 9.1**

Property 27: Progress dashboard data
*For any* user, viewing the dashboard should display progress statistics including total sessions, topics explored, learning streaks, and activity visualizations.
**Validates: Requirements 9.2, 15.1**

Property 28: Weekly summary generation
*For any* user with activity in a given week, the system should generate a progress summary for that week.
**Validates: Requirements 9.4**

Property 29: Milestone recognition
*For any* learning milestone achieved by a user, the system should provide recognition and encouragement.
**Validates: Requirements 9.5**

Property 30: Rate limiting enforcement
*For any* user making API requests, the 101st request within a one-hour window should be rejected with a rate limit error.
**Validates: Requirements 10.1**

Property 31: Authentication requirement
*For any* protected API endpoint, requests without a valid authentication token should be rejected with an authentication error.
**Validates: Requirements 10.2**

Property 32: Sensitive data encryption
*For any* sensitive user data stored in the database (passwords, personal information), the data should be encrypted and not stored in plaintext.
**Validates: Requirements 10.5**

Property 33: Learning path generation
*For any* learning goal, the system should generate a structured learning path with ordered milestones, each containing title, description, and estimated hours.
**Validates: Requirements 11.1**

Property 34: Milestone progression
*For any* milestone in a learning path, marking it as complete should update the progress percentage and unlock the next milestone if one exists.
**Validates: Requirements 11.2**

Property 35: Learning path customization
*For any* learning path, users should be able to modify milestones (add, remove, reorder) and the changes should persist.
**Validates: Requirements 11.5**

Property 36: Offline content caching
*For any* content loaded while online, it should be cached locally and accessible when offline.
**Validates: Requirements 13.1**

Property 37: Offline queue management
*For any* user-generated content created while offline, it should be added to a sync queue and uploaded when connectivity is restored.
**Validates: Requirements 13.2, 13.3**

Property 38: Sync prioritization
*For any* sync operation, user-generated content should be synced before cached educational materials.
**Validates: Requirements 13.5**

Property 39: Learning pattern analysis
*For any* user with sufficient activity data (>10 sessions), the analytics tracker should identify peak productivity hours and optimal session lengths.
**Validates: Requirements 15.2**

Property 40: Knowledge gap identification
*For any* user with repeated questions on the same topic, the system should highlight that topic as a knowledge gap and suggest focused practice.
**Validates: Requirements 15.3**

Property 41: Personalized benchmark comparison
*For any* user's progress metrics, comparisons should be made against the user's own historical baseline, not against other users.
**Validates: Requirements 15.4**

## Error Handling

### Error Categories

**1. Authentication Errors**
- Invalid credentials (401 Unauthorized)
- Expired tokens (401 Unauthorized)
- Missing authentication (401 Unauthorized)
- Insufficient permissions (403 Forbidden)

**2. Validation Errors**
- Invalid input format (400 Bad Request)
- Missing required fields (400 Bad Request)
- Duplicate email registration (409 Conflict)
- Invalid file format (400 Bad Request)

**3. Resource Errors**
- Session not found (404 Not Found)
- User not found (404 Not Found)
- Document not found (404 Not Found)

**4. Rate Limiting Errors**
- Too many requests (429 Too Many Requests)
- Quota exceeded (429 Too Many Requests)

**5. Service Errors**
- LLM provider unavailable (503 Service Unavailable)
- Database connection failure (503 Service Unavailable)
- Vector store unavailable (503 Service Unavailable)
- Embedding service failure (503 Service Unavailable)

**6. Content Moderation Errors**
- Inappropriate content detected (400 Bad Request)
- Harmful query blocked (400 Bad Request)

### Error Response Format

All API errors follow a consistent format:

```json
{
  "error": {
    "code": "ERROR_CODE",
    "message": "Human-readable error message",
    "details": {
      "field": "Additional context",
      "timestamp": "2024-01-01T00:00:00Z"
    }
  }
}
```

### Error Handling Strategies

**Frontend Error Handling:**
1. Display user-friendly error messages
2. Retry transient failures (503 errors) with exponential backoff
3. Redirect to login on authentication errors
4. Cache failed requests for offline retry
5. Log errors to analytics for monitoring

**Backend Error Handling:**
1. Catch and log all exceptions
2. Return appropriate HTTP status codes
3. Sanitize error messages (no sensitive data)
4. Implement circuit breakers for external services
5. Graceful degradation (fallback to base LLM when RAG fails)

**LLM Provider Fallback:**
- Primary: Ollama (local)
- Fallback: OpenAI API (cloud)
- If both fail: Return cached response or error message

**Database Connection Pooling:**
- Maintain connection pool with health checks
- Retry failed queries with exponential backoff
- Circuit breaker after 3 consecutive failures

## Testing Strategy

### Dual Testing Approach

The BharatSkill Copilot platform requires both unit testing and property-based testing for comprehensive coverage:

**Unit Tests** focus on:
- Specific examples and edge cases
- Integration points between components
- Error conditions and exception handling
- Mock external dependencies (LLM, database)

**Property-Based Tests** focus on:
- Universal properties that hold for all inputs
- Comprehensive input coverage through randomization
- Invariants and round-trip properties
- Minimum 100 iterations per property test

### Property-Based Testing Configuration

**Framework Selection:**
- Python backend: Hypothesis
- TypeScript frontend: fast-check

**Test Configuration:**
```python
# Python example with Hypothesis
@given(
    name=st.text(min_size=1, max_size=100),
    email=st.emails(),
    password=st.text(min_size=8, max_size=128),
    grade_level=st.sampled_from(['6', '7', '8', '9', '10', '11', '12', 'college'])
)
@settings(max_examples=100)
def test_user_registration_creates_complete_account(name, email, password, grade_level):
    """
    Feature: bharatskill-copilot-platform
    Property 1: User registration creates complete account
    
    For any valid user registration data, creating a user account should result
    in both a User record and an associated LearningProfile record being persisted
    in the database, and the password should be stored as a hash.
    """
    # Test implementation
    pass
```

**Test Tagging Convention:**
Every property-based test must include a comment with:
- Feature name: `bharatskill-copilot-platform`
- Property number and description from this design document
- Requirements validation reference

### Unit Testing Strategy

**Backend Unit Tests (pytest):**
- Test each service class independently
- Mock external dependencies (LLM, vector store)
- Test error handling paths
- Test database operations with test database
- Aim for 80%+ code coverage

**Frontend Unit Tests (Jest/Vitest):**
- Test React components with React Testing Library
- Test state management (Zustand stores)
- Test API client functions
- Test utility functions
- Mock API responses

**Integration Tests:**
- Test API endpoints end-to-end
- Test authentication flow
- Test chat flow with mocked LLM
- Test RAG pipeline with test documents
- Test offline sync behavior

### Test Organization

```
backend/
  tests/
    unit/
      test_chat_manager.py
      test_rag_service.py
      test_llm_provider.py
      test_auth.py
    integration/
      test_chat_api.py
      test_user_api.py
    property/
      test_properties_auth.py
      test_properties_chat.py
      test_properties_rag.py
      test_properties_analytics.py

frontend/
  __tests__/
    unit/
      components/
      hooks/
      lib/
    integration/
      chat-flow.test.ts
      auth-flow.test.ts
    property/
      properties-chat.test.ts
      properties-offline.test.ts
```

### Testing Best Practices

1. **Isolation**: Each test should be independent and not rely on other tests
2. **Determinism**: Tests should produce consistent results
3. **Speed**: Unit tests should run quickly (<1s each)
4. **Clarity**: Test names should clearly describe what is being tested
5. **Coverage**: Aim for high coverage but prioritize critical paths
6. **Mocking**: Mock external services to avoid flaky tests
7. **Data Generation**: Use property-based testing libraries for random data
8. **Assertions**: Make specific assertions about expected behavior

### Continuous Integration

- Run all tests on every pull request
- Block merges if tests fail
- Generate coverage reports
- Run property tests with higher iteration counts in CI (500+ examples)
- Performance benchmarks for critical paths

## Security Considerations

### Authentication and Authorization

- JWT tokens with short expiration (30 minutes)
- Refresh token mechanism for seamless re-authentication
- Password hashing with bcrypt (cost factor 12)
- Rate limiting on authentication endpoints (5 attempts per 15 minutes)

### Data Protection

- Encrypt sensitive data at rest (AES-256)
- Use TLS 1.3 for all data in transit
- Sanitize all user inputs to prevent injection attacks
- Implement CSRF protection for state-changing operations

### API Security

- CORS configuration restricting to authorized domains
- API rate limiting (100 requests/hour per user)
- Request size limits (10MB max)
- Input validation using Pydantic schemas

### Content Moderation

- Filter inappropriate queries before sending to LLM
- Log and flag suspicious activity patterns
- Implement content safety checks on LLM responses
- Block harmful or dangerous content generation

### Privacy

- Minimal data collection (only what's necessary)
- User data isolation (users can only access their own data)
- Data retention policies (delete old sessions after 1 year)
- GDPR compliance considerations for international users

## Performance Optimization

### Caching Strategy

**Frontend Caching:**
- Cache API responses in React Query (5-minute stale time)
- IndexedDB for offline content storage
- Service worker for static asset caching

**Backend Caching:**
- Redis cache for frequently accessed data
- Cache user profiles (15-minute TTL)
- Cache course recommendations (1-hour TTL)
- Cache vector search results (5-minute TTL)

### Database Optimization

- Index frequently queried fields (user_id, session_id, timestamp)
- Use connection pooling (max 20 connections)
- Implement pagination for large result sets
- Use database query optimization (EXPLAIN ANALYZE)

### LLM Optimization

- Batch embedding generation for multiple documents
- Stream LLM responses for better perceived performance
- Implement response caching for common queries
- Use smaller models for simple tasks

### Vector Search Optimization

- Use approximate nearest neighbor search (HNSW algorithm)
- Limit search to top-k results (k=5)
- Pre-filter by metadata before vector search
- Batch vector operations when possible

## Deployment Architecture

### Production Environment

```
┌─────────────────┐
│   CloudFront    │  (CDN for static assets)
└────────┬────────┘
         │
┌────────▼────────┐
│   ALB/Nginx     │  (Load balancer)
└────────┬────────┘
         │
    ┌────┴────┐
    │         │
┌───▼──┐  ┌──▼───┐
│ ECS  │  │ ECS  │  (Container instances)
│ Task │  │ Task │
└───┬──┘  └──┬───┘
    │        │
    └────┬───┘
         │
┌────────▼────────┐
│   RDS Postgres  │  (Managed database)
└─────────────────┘

┌─────────────────┐
│   S3 Bucket     │  (Document storage)
└─────────────────┘

┌─────────────────┐
│   ElastiCache   │  (Redis cache)
└─────────────────┘
```

### Scaling Strategy

**Horizontal Scaling:**
- Auto-scaling ECS tasks based on CPU/memory
- Scale from 2 to 10 instances based on load
- Stateless API design enables easy scaling

**Database Scaling:**
- Read replicas for analytics queries
- Connection pooling to handle concurrent requests
- Vertical scaling for primary database

**LLM Scaling:**
- Multiple Ollama instances behind load balancer
- Fallback to OpenAI API during high load
- Queue system for non-urgent requests

### Monitoring and Observability

**Metrics:**
- API response times (p50, p95, p99)
- Error rates by endpoint
- LLM generation latency
- Database query performance
- Cache hit rates

**Logging:**
- Structured JSON logs
- Centralized logging (CloudWatch/ELK)
- Log levels: DEBUG, INFO, WARNING, ERROR
- Request tracing with correlation IDs

**Alerting:**
- High error rate (>5%)
- Slow response times (>2s p95)
- Service unavailability
- Database connection failures
- Rate limit violations

## Future Enhancements

1. **Voice Interface**: Add speech-to-text and text-to-speech for voice interactions
2. **Mobile Apps**: Native iOS and Android applications
3. **Gamification**: Points, badges, and leaderboards for engagement
4. **Peer Learning**: Connect students for collaborative learning
5. **Video Content**: Integrate video explanations and tutorials
6. **Advanced Analytics**: ML-powered learning insights and predictions
7. **More Languages**: Support for regional Indian languages (Tamil, Telugu, Bengali, etc.)
8. **Offline Mode**: Full offline functionality with local LLM
9. **Parent Dashboard**: Progress tracking for parents/guardians
10. **Teacher Tools**: Classroom management and assignment features
