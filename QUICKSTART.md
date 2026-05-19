# Quick Start Guide - Listora AI

Get Listora AI up and running in 5 minutes!

## Prerequisites Check

Before starting, ensure you have:
- ✅ Python 3.13.2 installed (`python --version`)
- ✅ Node.js 16+ installed (`node --version`)
- ✅ MongoDB installed and running (`mongod --version`)

## Step 1: Clone/Navigate to Project

```bash
cd AgentCart
```

## Step 2: Backend Setup (2 minutes)

```bash
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Copy environment file
cp .env.example .env

# Start MongoDB (if not running)
# Windows: mongod
# Linux/Mac: sudo systemctl start mongod

# Run backend server
uvicorn app.main:app --reload --reload-dir app --port 8000
```

Backend is now running at: **http://localhost:8000**

API Docs: **http://localhost:8000/docs**

## Step 3: Frontend Setup (2 minutes)

Open a new terminal window:

```bash
# Navigate to frontend
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

Frontend is now running at: **http://localhost:3000**

## Step 4: Start Using Listora AI!

1. **Open Browser**: Go to http://localhost:3000

2. **Register Account**:
   - Username: `testuser`
   - Email: `test@example.com`
   - Password: `password123`

3. **Add Your First Product**:
   - Click "Add Product" tab
   - Fill in:
     - Product Name: "Premium Wireless Headphones"
     - Brand: "TechSound"
     - Category: "Electronics"
     - Price: 99.99
     - Stock: 50
   - Click "Create Product"

4. **Generate AI Content**:
   - Go to "Products" tab
   - Click "Generate AI" button
   - OR go to "AI Content" tab, select product, generate

5. **Create Instagram Post**:
   - Select product(s) using checkbox
   - Go to "Instagram Posts" tab
   - Fill in optional fields (tone, discount, etc.)
   - Click "Generate Instagram Post"

6. **Download Report**:
   - Go to "Reports" tab
   - Click "Download Excel Report"

## Common Commands

### Backend
```bash
# Start backend
cd backend
source venv/bin/activate  # or venv\Scripts\activate on Windows
uvicorn app.main:app --reload --reload-dir app --port 8000

# Stop: Ctrl+C
```

### Frontend
```bash
# Start frontend
cd frontend
npm run dev

# Stop: Ctrl+C
```

### MongoDB
```bash
# Start MongoDB
# Windows:
mongod

# Linux/Mac:
sudo systemctl start mongod

# Check status:
mongosh  # MongoDB shell
```

## Test the System

### Test 1: Product Validation
1. Add product with minimal info
2. Click "Validate" button
3. See AI suggestions for improvements

### Test 2: AI Content Generation
1. Add product with name, brand, category
2. Generate AI content
3. Review and apply to product

### Test 3: Instagram Post
1. Select 2-3 products
2. Set tone to "Festive"
3. Add discount "25% OFF"
4. Generate and copy content

### Test 4: Report Generation
1. Create multiple products
2. Download Excel report
3. Send email report (check console for mock email)

## Troubleshooting

### MongoDB not connecting?
```bash
# Check if MongoDB is running
mongosh

# If not, start it:
# Windows: mongod
# Linux/Mac: sudo systemctl start mongod
```

### Port 8000 already in use?
```bash
# Use different port
uvicorn app.main:app --reload --reload-dir app --port 8001

# Update frontend/.env
VITE_API_URL=http://localhost:8001
```

### Module not found error?
```bash
# Ensure virtual environment is activated
cd backend
source venv/bin/activate  # or venv\Scripts\activate

# Reinstall dependencies
pip install -r requirements.txt
```

### Frontend not loading?
```bash
# Clear node_modules and reinstall
cd frontend
rm -rf node_modules
npm install
npm run dev
```

## Next Steps

Now that you're up and running:

1. ✅ Explore all features in the dashboard
2. ✅ Read the full [README.md](README.md) for detailed documentation
3. ✅ Try different marketplaces (Flipkart support coming soon!)
4. ✅ Customize AI provider (OpenAI/Gemini integration available)
5. ✅ Deploy to production (see README.md for deployment guide)

## Sample Use Case

**Scenario**: Local shop owner wants to list 10 products on Amazon

1. **Bulk Add Products**: Add 10 products via "Add Product" form
2. **Validate All**: Click "Validate" on each to ensure completeness
3. **Generate AI Content**: Generate AI content for each product
4. **Review & Approve**: Review AI content and apply to products
5. **Submit to Amazon**: Click "Submit" for mock Amazon submission
6. **Create Instagram Posts**: Select products, generate promotional posts
7. **Download Report**: Get Excel report of all listings
8. **Email Report**: Send report to business owner

Total time: ~15 minutes for 10 products!

---

**Enjoy using Listora AI!** 🚀

For help, check [README.md](README.md) or create an issue.
