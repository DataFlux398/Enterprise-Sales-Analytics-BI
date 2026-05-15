# Installation & Setup Guide

## 📋 Prerequisites

- **Python 3.8+**
- **Node.js 14+**
- **PostgreSQL 13+** (or Docker)
- **Git**
- **Docker & Docker Compose** (optional, for containerized setup)

---

## 🚀 Quick Start (Docker Recommended)

### Option 1: Docker Setup (Easiest)

```bash
# Clone the repository
git clone https://github.com/yourusername/enterprise-sales-bi.git
cd enterprise-sales-bi

# Start all services
docker-compose up -d

# Check status
docker-compose ps
```

**Access the applications:**
- Frontend: http://localhost:3000
- Backend API: http://localhost:5000
- Streamlit Dashboard: http://localhost:8501
- Database: localhost:5432

---

## 💻 Manual Setup

### Step 1: Backend Setup (Flask)

```bash
# Navigate to backend directory
cd Backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env

# Configure environment variables
# Edit .env and set:
# - DATABASE_URL
# - SECRET_KEY
# - FLASK_PORT

# Set up database
export FLASK_APP=app.py
flask db init
flask db migrate
flask db upgrade

# Or with psql (if using PostgreSQL directly):
psql -U postgres -f ../Data/database_schema.sql

# Run the server
python app.py
```

**Backend will run on:** http://localhost:5000

---

### Step 2: Frontend Setup (React)

```bash
# Navigate to frontend directory
cd Frontend

# Install dependencies
npm install

# Create .env file
cp .env.example .env

# Configure environment variables
# Edit .env and set:
# REACT_APP_API_URL=http://localhost:5000/api/v1

# Start development server
npm run dev
```

**Frontend will run on:** http://localhost:3000 (or http://localhost:5173 with Vite)

---

### Step 3: Streamlit Dashboard Setup

```bash
# Navigate to Streamlit directory
cd Streamlit

# Install dependencies (or use existing venv)
pip install -r requirements.txt

# Run dashboard
streamlit run dashboard.py
```

**Dashboard will run on:** http://localhost:8501

---

## 🔧 Database Setup

### Using PostgreSQL

```bash
# Connect to PostgreSQL
psql -U postgres

# Create database
CREATE DATABASE sales_db;
CREATE USER salesuser WITH PASSWORD 'password123';
ALTER ROLE salesuser SET client_encoding TO 'utf8';
ALTER ROLE salesuser SET default_transaction_isolation TO 'read committed';
ALTER ROLE salesuser SET default_transaction_deferrable TO on;
ALTER ROLE salesuser CREATEDB;
GRANT ALL PRIVILEGES ON DATABASE sales_db TO salesuser;

# Exit psql
\q

# Import schema
psql -U salesuser -d sales_db -f enterprise-sales-bi/Data/database_schema.sql
```

### Using MongoDB (Alternative)

```bash
# Install MongoDB locally or use Docker
docker run -d -p 27017:27017 --name mongodb mongo:latest

# Connection string in .env
DATABASE_URL=mongodb://localhost:27017/sales_db
```

---

## 📊 Loading Sample Data

### Python Script

```bash
cd Backend

# Create and run data loader
python -c "
from analytics import DataProcessor, SalesAnalytics
import pandas as pd

# Generate sample data
sales_df = pd.read_csv('../Data/sales_sample.csv')
cleaned = DataProcessor.clean_sales_data(sales_df)
print(f'Loaded {len(cleaned)} sales records')
"
```

### Manual SQL

```bash
psql -U salesuser -d sales_db << EOF

-- Insert sample customers
INSERT INTO customers (name, email, region, status) VALUES
('Acme Corp', 'contact@acme.com', 'North', 'active'),
('TechStart Inc', 'sales@techstart.com', 'South', 'active'),
('Global Systems', 'info@globalsys.com', 'East', 'active'),
('Innovate Solutions', 'team@innovate.com', 'West', 'active');

-- Insert sample products
INSERT INTO products (name, category, price, cost) VALUES
('Enterprise License', 'Software', 10000, 1000),
('Premium Support', 'Services', 5000, 2000),
('Hardware Bundle', 'Hardware', 25000, 15000),
('Consulting Services', 'Services', 15000, 5000);

-- Verify data
SELECT COUNT(*) FROM customers;
SELECT COUNT(*) FROM products;

EOF
```

---

## 🔐 Environment Variables Configuration

Create `.env` files in each directory:

### Backend/.env
```
DATABASE_URL=postgresql://salesuser:password123@localhost:5432/sales_db
FLASK_ENV=development
FLASK_DEBUG=True
SECRET_KEY=your-secret-key-here
JWT_SECRET_KEY=your-jwt-secret-here
```

### Frontend/.env
```
REACT_APP_API_URL=http://localhost:5000/api/v1
REACT_APP_ENV=development
```

---

## ✅ Verification Checklist

After setup, verify everything is working:

- [ ] Backend API: `curl http://localhost:5000/api/v1/health`
- [ ] Frontend loads: Open http://localhost:3000 in browser
- [ ] Streamlit dashboard: http://localhost:8501
- [ ] Database connection: Can connect to PostgreSQL
- [ ] Sample data loaded: Run `curl http://localhost:5000/api/v1/customers`

Expected responses:
```json
{
  "status": "healthy",
  "timestamp": "2024-05-13T10:30:00",
  "service": "Enterprise Sales & Analytics BI"
}
```

---

## 🐛 Troubleshooting

### Port Already in Use

```bash
# Kill process on port
# Windows:
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# macOS/Linux:
lsof -ti:5000 | xargs kill -9
```

### Database Connection Error

```bash
# Check PostgreSQL is running
psql -U postgres -c "SELECT 1"

# Reset database
dropdb -U postgres sales_db
createdb -U postgres sales_db
psql -U postgres -d sales_db -f Data/database_schema.sql
```

### Missing Dependencies

```bash
# Reinstall all dependencies
pip install -r Backend/requirements.txt --force-reinstall
npm install --force  # in Frontend directory
```

### API Not Responding

```bash
# Check backend logs
tail -f Backend/logs/app.log

# Restart backend
python Backend/app.py
```

---

## 📚 Additional Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [React Documentation](https://react.dev/)
- [PostgreSQL Docs](https://www.postgresql.org/docs/)
- [Streamlit Docs](https://docs.streamlit.io/)

---

## 🆘 Getting Help

If you encounter issues:

1. Check logs: `Backend/logs/app.log`
2. Review error messages carefully
3. Check environment variables in `.env`
4. Ensure all dependencies are installed
5. Verify database is running and accessible
6. Check port availability

---

**Last Updated:** May 13, 2024
