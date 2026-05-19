# Listora AI - Product Listing Assistant

An **Agentic AI-based ecommerce product listing assistant** for small-scale vendors, shop owners, and local sellers who currently list products manually on platforms like Amazon, IndiaMART, Flipkart, etc.

## Overview

Listora AI helps small vendors automate product listing workflows using AI agents that:
- Validate product data
- Generate compelling titles, descriptions, and SEO keywords
- Create Instagram marketing content
- Map products to marketplace-specific formats
- Generate Excel reports and email notifications

### Key Features

- **Multi-Agent AI Workflow**: Specialized AI agents work together to process product listings
- **Amazon Integration**: Mock Amazon marketplace integration (extensible to Flipkart, IndiaMART, Shopify, etc.)
- **Instagram Marketing**: Generate captions, hashtags, and promotional content
- **Product Validation**: AI-powered validation with suggestions
- **Reporting**: Excel reports, email notifications, and WhatsApp message generation
- **User Approval**: All AI-generated content requires user approval before final execution
- **Extensible Architecture**: Pluggable AI providers (OpenAI, Gemini, local models)

## Tech Stack

### Backend
- **FastAPI**: Modern Python web framework
- **MongoDB**: NoSQL database with Motor async driver
- **Pydantic**: Data validation
- **JWT Authentication**: Secure user authentication
- **Agentic AI System**: Custom agent orchestration

### Frontend
- **React**: UI library
- **Vite**: Build tool and dev server
- **Axios**: HTTP client

## Project Structure

```
AgentCart/
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI application entry
│   │   ├── config.py            # Configuration settings
│   │   ├── database.py          # MongoDB connection
│   │   ├── models/              # Database models
│   │   │   ├── user.py
│   │   │   ├── product.py
│   │   │   ├── workflow.py
│   │   │   ├── ai_content.py
│   │   │   └── marketplace_template.py
│   │   ├── schemas/             # Pydantic schemas
│   │   │   ├── auth.py
│   │   │   ├── product.py
│   │   │   ├── workflow.py
│   │   │   └── ai_content.py
│   │   ├── routes/              # API routes
│   │   │   ├── auth.py
│   │   │   ├── products.py
│   │   │   ├── ai.py
│   │   │   ├── workflow.py
│   │   │   ├── reports.py
│   │   │   └── marketplace.py
│   │   ├── services/            # Business logic
│   │   │   ├── ai/              # AI provider abstraction
│   │   │   │   ├── base_ai_provider.py
│   │   │   │   ├── mock_ai_provider.py
│   │   │   │   └── ai_factory.py
│   │   │   ├── agents/          # AI agents
│   │   │   │   ├── base_agent.py
│   │   │   │   ├── product_validation_agent.py
│   │   │   │   ├── content_generation_agent.py
│   │   │   │   ├── marketplace_mapping_agent.py
│   │   │   │   ├── instagram_marketing_agent.py
│   │   │   │   ├── report_agent.py
│   │   │   │   └── orchestrator_agent.py
│   │   │   ├── marketplace/     # Marketplace integrations
│   │   │   │   └── amazon_service.py
│   │   │   ├── reports/         # Report generation
│   │   │   │   └── excel_report_generator.py
│   │   │   └── notification/    # Email/WhatsApp
│   │   │       └── email_service.py
│   │   ├── workflows/           # Workflow engine
│   │   │   └── workflow_engine.py
│   │   └── utils/               # Utilities
│   │       └── auth.py
│   ├── requirements.txt
│   ├── .env.example
│   └── .gitignore
│
├── frontend/
│   ├── src/
│   │   ├── components/          # React components
│   │   │   ├── ProductForm.jsx
│   │   │   ├── ProductList.jsx
│   │   │   ├── AIContentPreview.jsx
│   │   │   ├── InstagramGenerator.jsx
│   │   │   ├── WorkflowTimeline.jsx
│   │   │   └── ReportSection.jsx
│   │   ├── pages/               # Page components
│   │   │   ├── LoginPage.jsx
│   │   │   └── Dashboard.jsx
│   │   ├── services/            # API services
│   │   │   └── api.js
│   │   ├── styles/              # CSS styles
│   │   │   └── index.css
│   │   ├── App.jsx              # Main app component
│   │   └── main.jsx             # Entry point
│   ├── index.html
│   ├── vite.config.js
│   ├── package.json
│   ├── .env.example
│   └── .gitignore
│
└── README.md
```

## Installation & Setup

### Prerequisites

- **Python 3.13.2**
- **Node.js 16+**
- **MongoDB** (local or cloud instance)

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment:
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create `.env` file:
```bash
cp .env.example .env
```

5. Edit `.env` and configure:
```env
MONGODB_URL=mongodb://localhost:27017
MONGODB_DB_NAME=listora_ai
SECRET_KEY=your-secret-key-change-this
AI_PROVIDER=mock
```

6. Start MongoDB (if running locally):
```bash
# Windows
mongod

# Linux/Mac
sudo systemctl start mongod
```

7. Run the backend server:
```bash
uvicorn app.main:app --reload --reload-dir app --host 0.0.0.0 --port 8000
```

Backend will be available at: `http://localhost:8000`

API docs at: `http://localhost:8000/docs`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Create `.env` file:
```bash
cp .env.example .env
```

4. Edit `.env` (optional):
```env
VITE_API_URL=http://localhost:8000
```

5. Start the development server:
```bash
npm run dev
```

Frontend will be available at: `http://localhost:3000`

## Usage Guide

### 1. Register/Login

- Open `http://localhost:3000`
- Register a new account or login
- Credentials are stored securely with JWT authentication

### 2. Add Products

- Navigate to **Add Product** tab
- Fill in product details:
  - Product Name (required)
  - Price (required)
  - Stock Quantity (required)
  - Brand, Category, Description, etc. (optional)
- Click **Create Product**

### 3. Validate Products

- Go to **Products** tab
- Click **Validate** on any product
- AI will check for missing fields and provide suggestions

### 4. Generate AI Content

- **Option A**: From Products tab
  - Click **Generate AI** on a product
  - Content will be generated automatically

- **Option B**: From AI Content tab
  - Select a product from dropdown
  - Click **Generate AI Content**
  - Review the generated title, description, bullet points, and SEO keywords
  - Click **Apply to Product** to save

### 5. Create Instagram Posts

- Go to **Instagram Posts** tab
- Select products from the Products tab (use checkboxes)
- Fill in optional fields:
  - Festival/Offer (e.g., "Diwali Sale")
  - Discount (e.g., "20% OFF")
  - Target Audience
  - Tone (Friendly, Professional, Luxury, etc.)
- Click **Generate Instagram Post**
- Copy the caption, hashtags, and promotional content

### 6. Submit to Marketplace

- From Products tab, click **Submit** on a product
- This will mock-submit to Amazon (real integration requires Amazon SP-API credentials)

### 7. Generate Reports

- Go to **Reports** tab
- Select specific products or use all products
- Options:
  - **Download Excel Report**: Get detailed product listing report
  - **Send Email Report**: Send report to your email
  - **Generate WhatsApp Message**: Get formatted message for WhatsApp

## API Endpoints

### Authentication
- `POST /auth/register` - Register new user
- `POST /auth/login` - Login user
- `GET /auth/me` - Get current user info

### Products
- `GET /products` - Get all products
- `GET /products/{id}` - Get product by ID
- `POST /products` - Create product
- `PUT /products/{id}` - Update product
- `DELETE /products/{id}` - Delete product

### AI
- `POST /ai/generate-listing/{product_id}` - Generate AI listing content
- `POST /ai/generate-instagram-post` - Generate Instagram post
- `POST /ai/validate-product/{product_id}` - Validate product

### Workflow
- `POST /workflow/start` - Start workflow
- `POST /workflow/approve-action` - Approve workflow step
- `GET /workflow/status/{workflow_id}` - Get workflow status

### Reports
- `GET /reports/excel` - Download Excel report
- `POST /reports/email` - Send email report
- `POST /reports/whatsapp-message` - Generate WhatsApp message

### Marketplace
- `POST /marketplace/amazon/prepare-listing` - Prepare Amazon listing
- `POST /marketplace/amazon/submit-listing` - Submit to Amazon (Mock)

## Agent System

Listora AI uses a multi-agent architecture:

### 1. Product Validation Agent
- Validates product data
- Checks for missing required fields
- Provides suggestions for improvement
- Flags warnings

### 2. Content Generation Agent
- Generates product titles
- Creates descriptions
- Generates bullet points
- Creates SEO keywords
- **Requires user approval**

### 3. Marketplace Mapping Agent
- Maps generic product data to marketplace-specific formats
- Currently supports Amazon
- Extensible to Flipkart, IndiaMART, Shopify, etc.

### 4. Instagram Marketing Agent
- Creates Instagram captions
- Generates hashtags
- Creates banner text
- Creates promotional copy
- **Requires user approval**

### 5. Report Agent
- Generates product listing reports
- Creates Excel files
- Prepares email content

### 6. Orchestrator Agent
- Manages workflow execution
- Decides which agents to call
- Maintains workflow state

## Extensibility

### Adding New AI Providers

1. Create a new provider class in `backend/app/services/ai/`:

```python
from .base_ai_provider import BaseAIProvider

class OpenAIProvider(BaseAIProvider):
    async def generate_listing_content(self, product_data):
        # Implementation using OpenAI API
        pass
```

2. Update `ai_factory.py`:

```python
if provider_type == "openai":
    return OpenAIProvider(api_key=settings.OPENAI_API_KEY)
```

3. Configure in `.env`:

```env
AI_PROVIDER=openai
OPENAI_API_KEY=your-key
```

### Adding New Marketplaces

1. Create marketplace service in `backend/app/services/marketplace/`:

```python
class FlipkartMarketplaceService:
    async def prepare_listing(self, product_data, mapped_data):
        # Implementation
        pass
```

2. Update `marketplace_mapping_agent.py`:

```python
if marketplace == "flipkart":
    mapped_data = self._map_to_flipkart_format(product)
```

### Adding New Agents

1. Create agent in `backend/app/services/agents/`:

```python
from .base_agent import BaseAgent

class MyCustomAgent(BaseAgent):
    async def execute(self, input_data):
        # Implementation
        pass
```

2. Register in `workflow_engine.py`

## Production Deployment

### Backend

1. Set environment to production:
```env
ENVIRONMENT=production
DEBUG=false
```

2. Use production-grade WSGI server:
```bash
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker
```

3. Use MongoDB Atlas or managed MongoDB
4. Configure real SMTP for emails
5. Set strong `SECRET_KEY`

### Frontend

1. Build for production:
```bash
npm run build
```

2. Serve with nginx or deploy to Vercel/Netlify
3. Update `VITE_API_URL` to production backend URL

### Security Checklist

- [ ] Change default `SECRET_KEY`
- [ ] Use HTTPS for production
- [ ] Configure CORS for specific origins
- [ ] Use environment variables for sensitive data
- [ ] Enable rate limiting
- [ ] Use MongoDB authentication
- [ ] Validate all user inputs
- [ ] Implement proper error handling

## Future Enhancements

### Phase 2
- [ ] Real Amazon SP-API integration
- [ ] Flipkart marketplace integration
- [ ] IndiaMART integration
- [ ] Image upload and storage (S3/GCP)
- [ ] Bulk product upload (CSV/Excel)

### Phase 3
- [ ] OpenAI/Gemini AI providers
- [ ] Image generation for product banners
- [ ] WhatsApp Business API integration
- [ ] Multi-language support
- [ ] Analytics dashboard

### Phase 4
- [ ] Shopify integration
- [ ] Meesho integration
- [ ] Inventory management
- [ ] Order tracking
- [ ] Customer management

## Troubleshooting

### MongoDB Connection Error
```
Error: Could not connect to MongoDB
```
**Solution**: Ensure MongoDB is running and `MONGODB_URL` in `.env` is correct

### Port Already in Use
```
Error: Address already in use
```
**Solution**: Change port in command or kill process using the port

### Module Not Found
```
ModuleNotFoundError: No module named 'X'
```
**Solution**: Ensure virtual environment is activated and dependencies are installed

### CORS Error in Frontend
```
Access to fetch blocked by CORS policy
```
**Solution**: Ensure backend is running and `VITE_API_URL` is correct

## Contributing

This is an MVP. Contributions are welcome for:
- Bug fixes
- New marketplace integrations
- AI provider implementations
- UI/UX improvements
- Documentation updates

## License

MIT License - Free to use for personal and commercial projects

## Support

For issues, questions, or feature requests, please contact the development team or create an issue in the repository.

---

**Built with ❤️ for small vendors and local sellers**
