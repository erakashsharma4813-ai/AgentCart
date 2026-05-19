# Listora AI - Complete File Structure

## Overview

Total Files: 58
- Backend: 35 files
- Frontend: 18 files
- Documentation: 5 files

## Root Directory

```
AgentCart/
├── README.md                    # Main documentation
├── QUICKSTART.md               # Quick start guide
├── INSTALL.md                  # Installation guide
├── PROJECT_SUMMARY.md          # Project overview
├── FILE_STRUCTURE.md           # This file
├── start_backend.bat           # Windows backend launcher
├── start_backend.sh            # Mac/Linux backend launcher
├── start_frontend.bat          # Windows frontend launcher
├── start_frontend.sh           # Mac/Linux frontend launcher
├── backend/                    # Backend application
└── frontend/                   # Frontend application
```

## Backend Structure

### Configuration Files
```
backend/
├── requirements.txt            # Python dependencies
├── .env.example               # Environment variables template
├── .gitignore                 # Git ignore rules
└── app/
    ├── __init__.py            # Package marker
    ├── main.py                # FastAPI application entry point
    ├── config.py              # Configuration settings
    └── database.py            # MongoDB connection
```

### Models (Database Schemas)
```
app/models/
├── __init__.py                # Models package
├── user.py                    # User model
├── product.py                 # Product model with status enum
├── workflow.py                # Workflow and WorkflowStep models
├── ai_content.py              # AIGeneratedContent and InstagramPost
└── marketplace_template.py    # MarketplaceTemplate model
```

### Schemas (API Validation)
```
app/schemas/
├── __init__.py                # Schemas package
├── auth.py                    # Auth request/response schemas
├── product.py                 # Product CRUD schemas
├── workflow.py                # Workflow schemas
└── ai_content.py              # AI content schemas
```

### Routes (API Endpoints)
```
app/routes/
├── __init__.py                # Routes package
├── auth.py                    # POST /auth/register, /auth/login, GET /auth/me
├── products.py                # CRUD endpoints for products
├── ai.py                      # AI generation endpoints
├── workflow.py                # Workflow management endpoints
├── reports.py                 # Report generation endpoints
└── marketplace.py             # Marketplace integration endpoints
```

### Services (Business Logic)

#### AI Services
```
app/services/ai/
├── __init__.py                # AI package
├── base_ai_provider.py        # Abstract base class for AI providers
├── mock_ai_provider.py        # Mock AI implementation (MVP)
└── ai_factory.py              # Factory to create AI provider instances
```

#### Agent Services
```
app/services/agents/
├── __init__.py                          # Agents package
├── base_agent.py                        # Abstract base agent class
├── product_validation_agent.py          # Validates product data
├── content_generation_agent.py          # Generates listing content
├── marketplace_mapping_agent.py         # Maps to marketplace format
├── instagram_marketing_agent.py         # Creates Instagram content
├── report_agent.py                      # Generates reports
└── orchestrator_agent.py                # Orchestrates workflow
```

#### Marketplace Services
```
app/services/marketplace/
├── __init__.py                # Marketplace package
└── amazon_service.py          # Amazon integration (mock)
```

#### Report Services
```
app/services/reports/
├── __init__.py                         # Reports package
└── excel_report_generator.py           # Generates Excel reports
```

#### Notification Services
```
app/services/notification/
├── __init__.py                # Notification package
└── email_service.py           # Email and WhatsApp message generation
```

### Workflows
```
app/workflows/
├── __init__.py                # Workflows package
└── workflow_engine.py         # Workflow orchestration engine
```

### Utilities
```
app/utils/
├── __init__.py                # Utils package
└── auth.py                    # JWT authentication helpers
```

## Frontend Structure

### Configuration Files
```
frontend/
├── package.json               # NPM dependencies
├── vite.config.js            # Vite build configuration
├── index.html                # HTML entry point
├── .env.example              # Environment variables template
└── .gitignore                # Git ignore rules
```

### Source Files
```
frontend/src/
├── main.jsx                  # React entry point
└── App.jsx                   # Main app component with auth logic
```

### Pages
```
frontend/src/pages/
├── LoginPage.jsx             # Login/Register page
└── Dashboard.jsx             # Main dashboard with tabs
```

### Components
```
frontend/src/components/
├── ProductForm.jsx           # Product creation/editing form
├── ProductList.jsx           # Product listing table
├── AIContentPreview.jsx      # AI content generation and preview
├── InstagramGenerator.jsx    # Instagram post generator
├── WorkflowTimeline.jsx      # Workflow status visualization
└── ReportSection.jsx         # Report generation and analytics
```

### Services
```
frontend/src/services/
└── api.js                    # Axios API client with all endpoints
```

### Styles
```
frontend/src/styles/
└── index.css                 # Global CSS styles
```

## Key Files Explained

### Backend

**app/main.py**
- FastAPI application initialization
- CORS middleware configuration
- Router registration
- Startup/shutdown events

**app/config.py**
- Environment variable management
- Application settings
- Pydantic settings validation

**app/database.py**
- MongoDB async connection
- Database instance management

**app/services/ai/mock_ai_provider.py**
- Mock AI implementation for MVP
- Generates realistic product content
- Product validation logic
- Instagram content generation

**app/services/agents/content_generation_agent.py**
- Uses AI provider to generate content
- Stores results in database
- Requires user approval

**app/workflows/workflow_engine.py**
- Orchestrates multi-agent workflows
- Manages workflow state
- Handles user approvals

**app/routes/products.py**
- Product CRUD operations
- User ownership validation
- Status tracking

**app/routes/ai.py**
- AI content generation endpoints
- Product validation
- Instagram post creation

**app/services/reports/excel_report_generator.py**
- Creates styled Excel reports
- Product listing summary
- Uses openpyxl library

### Frontend

**src/App.jsx**
- Main application component
- Authentication state management
- Conditional rendering (Login vs Dashboard)

**src/pages/Dashboard.jsx**
- Tab-based navigation
- Product management
- Integrates all features

**src/components/ProductForm.jsx**
- Comprehensive product input form
- Validation
- Create/Edit modes

**src/components/ProductList.jsx**
- Product table with actions
- Bulk selection
- Quick actions (validate, generate, submit)

**src/components/AIContentPreview.jsx**
- Select product
- Generate AI content
- Preview and approve

**src/components/InstagramGenerator.jsx**
- Multi-product selection
- Customizable tone and context
- Copy to clipboard

**src/components/ReportSection.jsx**
- Excel report download
- Email report sending
- WhatsApp message generation
- Analytics summary

**src/services/api.js**
- Axios instance configuration
- JWT token injection
- All API endpoint functions
- Organized by feature

## File Relationships

### Data Flow

```
User Input (Frontend)
    ↓
API Call (src/services/api.js)
    ↓
Route Handler (app/routes/*.py)
    ↓
Agent/Service (app/services/agents/*.py)
    ↓
AI Provider (app/services/ai/*.py)
    ↓
Database (MongoDB via app/database.py)
    ↓
Response (JSON)
    ↓
Frontend Display (Components)
```

### Agent Workflow

```
Orchestrator Agent
    ↓
Product Validation Agent → Validates data
    ↓
Content Generation Agent → Generates listing (requires approval)
    ↓
Marketplace Mapping Agent → Maps to Amazon format
    ↓
Report Agent → Generates report
```

## Import Dependencies

### Backend
- FastAPI routes import from models, schemas, services
- Agents import from AI providers
- Services import from database
- All use app.config for settings

### Frontend
- Pages import from components
- Components import from services/api.js
- All use React hooks (useState, useEffect)

## Environment Files

### backend/.env
```
MONGODB_URL
SECRET_KEY
AI_PROVIDER
SMTP_*
AWS_*
```

### frontend/.env
```
VITE_API_URL
```

## Build Artifacts (Ignored by Git)

### Backend
- `__pycache__/`
- `venv/`
- `.env`
- `*.pyc`
- `uploads/`

### Frontend
- `node_modules/`
- `dist/`
- `.env`
- `.env.local`

## File Size Overview

- **Total Project**: ~500KB (excluding dependencies)
- **Backend Code**: ~100KB
- **Frontend Code**: ~80KB
- **Documentation**: ~50KB
- **Config Files**: ~10KB

## Modification Frequency

### Frequently Modified
- `app/services/agents/*.py` - Adding new agents
- `src/components/*.jsx` - UI improvements
- `app/routes/*.py` - New API endpoints

### Occasionally Modified
- `app/services/ai/*.py` - New AI providers
- `app/models/*.py` - New data models
- `app/services/marketplace/*.py` - New marketplaces

### Rarely Modified
- `app/config.py` - Core settings
- `app/database.py` - Database connection
- `src/services/api.js` - API client

## Navigation Tips

### Finding Features

**Want to add a new marketplace?**
1. Create `app/services/marketplace/[marketplace]_service.py`
2. Update `app/services/agents/marketplace_mapping_agent.py`
3. Add routes in `app/routes/marketplace.py`

**Want to add a new AI provider?**
1. Create `app/services/ai/[provider]_ai_provider.py`
2. Update `app/services/ai/ai_factory.py`
3. Configure in `.env`

**Want to add a new UI feature?**
1. Create component in `src/components/[Feature].jsx`
2. Import in `src/pages/Dashboard.jsx`
3. Add new tab if needed

**Want to add a new agent?**
1. Create `app/services/agents/[name]_agent.py`
2. Extend `BaseAgent`
3. Register in `app/workflows/workflow_engine.py`

## Quick File Lookup

| Need to... | File to Edit |
|------------|-------------|
| Add API endpoint | `app/routes/*.py` |
| Modify database schema | `app/models/*.py` |
| Change AI behavior | `app/services/ai/*.py` |
| Add agent logic | `app/services/agents/*.py` |
| Update UI | `src/components/*.jsx` |
| Modify styles | `src/styles/index.css` |
| Configure app | `app/config.py` or `.env` |
| Change API calls | `src/services/api.js` |

---

**Use this guide to navigate the Listora AI codebase efficiently!**
