# Installation Guide - Listora AI

Complete step-by-step installation guide for Windows, Mac, and Linux.

## System Requirements

### Minimum Requirements
- **OS**: Windows 10+, macOS 10.14+, or Linux (Ubuntu 20.04+)
- **RAM**: 4GB minimum, 8GB recommended
- **Storage**: 2GB free space
- **Internet**: Required for package downloads

### Software Requirements
- **Python**: 3.13.2
- **Node.js**: 16.0 or higher
- **MongoDB**: 4.4 or higher
- **Git**: (Optional) For version control

## Pre-Installation

### 1. Install Python

**Windows:**
1. Download from https://www.python.org/downloads/
2. Run installer, check "Add Python to PATH"
3. Verify: `python --version`

**Mac:**
```bash
brew install python@3.13
python3 --version
```

**Linux:**
```bash
sudo apt update
sudo apt install python3.13 python3-pip python3.13-venv
python3 --version
```

### 2. Install Node.js

**Windows:**
1. Download from https://nodejs.org/
2. Run installer
3. Verify: `node --version`

**Mac:**
```bash
brew install node
node --version
```

**Linux:**
```bash
curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -
sudo apt-get install -y nodejs
node --version
```

### 3. Install MongoDB

**Windows:**
1. Download MongoDB Community Server from https://www.mongodb.com/try/download/community
2. Run installer (default settings)
3. MongoDB will run as a service automatically

**Mac:**
```bash
brew tap mongodb/brew
brew install mongodb-community
brew services start mongodb-community
```

**Linux:**
```bash
wget -qO - https://www.mongodb.org/static/pgp/server-6.0.asc | sudo apt-key add -
echo "deb [ arch=amd64,arm64 ] https://repo.mongodb.org/apt/ubuntu focal/mongodb-org/6.0 multiverse" | sudo tee /etc/apt/sources.list.d/mongodb-org-6.0.list
sudo apt-get update
sudo apt-get install -y mongodb-org
sudo systemctl start mongod
sudo systemctl enable mongod
```

Verify MongoDB:
```bash
mongosh
# Should connect to MongoDB shell
# Type 'exit' to exit
```

## Installation Steps

### Step 1: Get the Code

If you have Git:
```bash
git clone <repository-url>
cd AgentCart
```

If you don't have Git, extract the ZIP file and navigate to the folder.

### Step 2: Backend Installation

```bash
# Navigate to backend directory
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

# Create environment file
cp .env.example .env

# Edit .env file if needed (optional for local development)
# You can use the default values for MVP
```

### Step 3: Frontend Installation

Open a new terminal window:

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Create environment file (optional)
cp .env.example .env
```

### Step 4: Database Setup

MongoDB should already be running. No additional setup needed for MVP.

The application will automatically create the database and collections on first run.

## Running the Application

### Option 1: Using Startup Scripts (Recommended)

**Windows:**
```bash
# In one terminal - Start Backend
start_backend.bat

# In another terminal - Start Frontend
start_frontend.bat
```

**Mac/Linux:**
```bash
# Make scripts executable (one time only)
chmod +x start_backend.sh start_frontend.sh

# In one terminal - Start Backend
./start_backend.sh

# In another terminal - Start Frontend
./start_frontend.sh
```

### Option 2: Manual Start

**Terminal 1 - Backend:**
```bash
cd backend
source venv/bin/activate  # or venv\Scripts\activate on Windows
uvicorn app.main:app --reload --reload-dir app --port 8000
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```

## Verification

After starting both servers:

1. **Backend Check**:
   - Open: http://localhost:8000
   - Should see: `{"name":"Listora AI","version":"1.0.0","status":"running"}`
   - API Docs: http://localhost:8000/docs

2. **Frontend Check**:
   - Open: http://localhost:3000
   - Should see: Listora AI login page

3. **MongoDB Check**:
   ```bash
   mongosh
   show dbs
   # Should connect successfully
   ```

## First Time Setup

1. **Register Account**:
   - Go to http://localhost:3000
   - Click "Register"
   - Fill in details and create account

2. **Test Product Creation**:
   - Login with your credentials
   - Click "Add Product" tab
   - Create a test product
   - Verify it appears in "Products" tab

3. **Test AI Generation**:
   - Select a product
   - Click "Generate AI"
   - Review generated content

## Troubleshooting

### Backend Issues

**Error: "Module not found"**
```bash
# Ensure virtual environment is activated
cd backend
source venv/bin/activate  # or venv\Scripts\activate
pip install -r requirements.txt
```

**Error: "Address already in use"**
```bash
# Port 8000 is occupied, use different port
uvicorn app.main:app --reload --reload-dir app --port 8001

# Update frontend/.env
VITE_API_URL=http://localhost:8001
```

**Error: "Could not connect to MongoDB"**
```bash
# Check if MongoDB is running
# Windows:
net start MongoDB

# Mac:
brew services start mongodb-community

# Linux:
sudo systemctl start mongod
```

### Frontend Issues

**Error: "npm: command not found"**
```bash
# Node.js not installed or not in PATH
# Reinstall Node.js and ensure it's added to PATH
```

**Error: "EADDRINUSE: port 3000 in use"**
```bash
# Kill process using port 3000
# Windows:
netstat -ano | findstr :3000
taskkill /PID <PID> /F

# Mac/Linux:
lsof -ti:3000 | xargs kill
```

**Error: "Failed to fetch"**
```bash
# Backend not running or wrong URL
# Ensure backend is running on port 8000
# Check frontend/.env has correct VITE_API_URL
```

### Database Issues

**MongoDB won't start**
```bash
# Check MongoDB service
# Windows:
sc query MongoDB

# Mac:
brew services list | grep mongodb

# Linux:
sudo systemctl status mongod

# Check logs
# Windows: C:\Program Files\MongoDB\Server\6.0\log\mongod.log
# Mac: /usr/local/var/log/mongodb/mongo.log
# Linux: /var/log/mongodb/mongod.log
```

## Configuration

### Backend Configuration (.env)

```env
# Database
MONGODB_URL=mongodb://localhost:27017
MONGODB_DB_NAME=listora_ai

# Security (Change in production!)
SECRET_KEY=your-secret-key-change-this
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=1440

# AI Provider
AI_PROVIDER=mock  # Options: mock, openai, gemini

# Email (Optional - leave blank for mock)
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USERNAME=
SMTP_PASSWORD=
SMTP_FROM_EMAIL=
```

### Frontend Configuration (.env)

```env
VITE_API_URL=http://localhost:8000
```

## Development Tips

### Auto-reload

Both backend and frontend support auto-reload:
- **Backend**: Automatically reloads on code changes (--reload flag)
- **Frontend**: Automatically reloads on code changes (Vite HMR)

### Debugging

**Backend:**
- Add print statements or use Python debugger
- Check terminal output for errors
- View API docs at http://localhost:8000/docs

**Frontend:**
- Use browser DevTools (F12)
- Check Console tab for errors
- Use React DevTools extension

### Database Inspection

```bash
# Connect to MongoDB
mongosh

# Use database
use listora_ai

# Show collections
show collections

# Query users
db.users.find()

# Query products
db.products.find()
```

## Updating the Application

```bash
# Backend
cd backend
source venv/bin/activate  # or venv\Scripts\activate
pip install -r requirements.txt --upgrade

# Frontend
cd frontend
npm install
```

## Uninstallation

```bash
# Stop all servers (Ctrl+C)

# Delete virtual environment
rm -rf backend/venv

# Delete node_modules
rm -rf frontend/node_modules

# Delete MongoDB data (optional)
# This will delete all data!
# mongosh
# use listora_ai
# db.dropDatabase()

# Delete project folder
cd ..
rm -rf AgentCart
```

## Next Steps

After successful installation:

1. Read [QUICKSTART.md](QUICKSTART.md) for usage guide
2. Check [README.md](README.md) for detailed documentation
3. Explore all features in the dashboard
4. Customize configuration as needed

## Support

If you encounter issues:

1. Check this installation guide
2. Review [README.md](README.md) troubleshooting section
3. Check error messages in terminal
4. Verify all prerequisites are installed
5. Create an issue in the repository

---

**Installation complete! Start using Listora AI to automate your product listings!** 🎉
