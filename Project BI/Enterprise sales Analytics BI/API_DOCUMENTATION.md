# API Documentation

## 📡 Base URL
```
http://localhost:5000/api/v1
```

---

## 🔐 Authentication

All endpoints use JWT (JSON Web Token) authentication.

### Headers Required
```
Authorization: Bearer <token>
Content-Type: application/json
```

---

## 📊 Health Check

### Check API Status
```http
GET /health
```

**Response (200):**
```json
{
  "status": "healthy",
  "timestamp": "2024-05-13T10:30:00",
  "service": "Enterprise Sales & Analytics BI"
}
```

---

## 💰 Sales Endpoints

### Get Sales Overview
```http
GET /sales/overview
```

**Query Parameters:**
- `start_date` (optional): ISO format date (2024-01-01)
- `end_date` (optional): ISO format date (2024-05-13)
- `region` (optional): Filter by region

**Response (200):**
```json
{
  "total_sales": 1250000.50,
  "total_transactions": 456,
  "average_transaction": 2742.10,
  "sales_by_region": [
    {
      "region": "North",
      "total": 350000.00
    },
    {
      "region": "South",
      "total": 300000.00
    },
    {
      "region": "East",
      "total": 400000.00
    },
    {
      "region": "West",
      "total": 200000.50
    }
  ]
}
```

---

### Get All Sales
```http
GET /sales?page=1&per_page=20
```

**Query Parameters:**
- `page` (default: 1): Page number
- `per_page` (default: 20): Records per page
- `region` (optional): Filter by region
- `status` (optional): Filter by status

**Response (200):**
```json
{
  "total": 1500,
  "pages": 75,
  "current_page": 1,
  "data": [
    {
      "id": 1,
      "customer_id": 10,
      "product_id": 5,
      "sales_rep_id": 2,
      "quantity": 5,
      "unit_price": 1000.00,
      "total_amount": 5000.00,
      "discount": 0,
      "final_amount": 5000.00,
      "status": "completed",
      "sale_date": "2024-05-10T14:30:00",
      "region": "North",
      "created_at": "2024-05-10T14:30:00"
    }
  ]
}
```

---

### Get Single Sale
```http
GET /sales/:id
```

**Path Parameters:**
- `id` (required): Sale ID

**Response (200):**
```json
{
  "id": 1,
  "customer_id": 10,
  "product_id": 5,
  "sales_rep_id": 2,
  "quantity": 5,
  "unit_price": 1000.00,
  "total_amount": 5000.00,
  "discount": 0,
  "final_amount": 5000.00,
  "status": "completed",
  "sale_date": "2024-05-10T14:30:00",
  "region": "North",
  "created_at": "2024-05-10T14:30:00"
}
```

---

### Create Sale
```http
POST /sales
```

**Request Body:**
```json
{
  "customer_id": 10,
  "product_id": 5,
  "sales_rep_id": 2,
  "quantity": 5,
  "unit_price": 1000.00,
  "discount": 0,
  "region": "North"
}
```

**Response (201):**
```json
{
  "id": 123,
  "message": "Sale created successfully"
}
```

---

## 👥 Customer Endpoints

### Get All Customers
```http
GET /customers?page=1&per_page=20
```

**Query Parameters:**
- `page` (default: 1)
- `per_page` (default: 20)
- `region` (optional): Filter by region
- `status` (optional): Filter by status

**Response (200):**
```json
{
  "total": 500,
  "pages": 25,
  "current_page": 1,
  "data": [
    {
      "id": 1,
      "name": "Acme Corporation",
      "email": "contact@acme.com",
      "phone": "+1-555-0100",
      "company": "Acme Corp",
      "industry": "Technology",
      "region": "North",
      "city": "New York",
      "country": "USA",
      "status": "active",
      "lifetime_value": 125000.00,
      "created_at": "2024-01-15T10:30:00"
    }
  ]
}
```

---

### Get Single Customer
```http
GET /customers/:id
```

**Response (200):**
```json
{
  "id": 1,
  "name": "Acme Corporation",
  "email": "contact@acme.com",
  "phone": "+1-555-0100",
  "company": "Acme Corp",
  "industry": "Technology",
  "region": "North",
  "city": "New York",
  "country": "USA",
  "status": "active",
  "lifetime_value": 125000.00,
  "created_at": "2024-01-15T10:30:00"
}
```

---

### Get Customer's Purchase History
```http
GET /customers/:id/purchases
```

**Response (200):**
```json
{
  "customer_id": 1,
  "total_purchases": 15,
  "total_spent": 125000.00,
  "purchases": [
    {
      "id": 1,
      "product_id": 5,
      "amount": 5000.00,
      "date": "2024-05-10T14:30:00"
    }
  ]
}
```

---

### Identify At-Risk Customers
```http
GET /customers/churn-risk?days_inactive=90
```

**Query Parameters:**
- `days_inactive` (default: 90): Days without purchase

**Response (200):**
```json
{
  "at_risk_count": 12,
  "customers": [
    {
      "id": 5,
      "name": "TechStart Inc",
      "email": "sales@techstart.com",
      "lifetime_value": 85000.00,
      "last_purchase": "2023-12-15T10:00:00",
      "days_since_purchase": 150
    }
  ]
}
```

---

## 📦 Product Endpoints

### Get All Products
```http
GET /products?page=1&per_page=20
```

**Query Parameters:**
- `page` (default: 1)
- `per_page` (default: 20)
- `category` (optional): Filter by category
- `is_active` (optional): true/false

**Response (200):**
```json
{
  "total": 200,
  "pages": 10,
  "current_page": 1,
  "data": [
    {
      "id": 1,
      "name": "Enterprise License",
      "description": "Annual enterprise software license",
      "category": "Software",
      "price": 10000.00,
      "cost": 1000.00,
      "stock_quantity": 50,
      "is_active": true,
      "created_at": "2024-01-01T00:00:00"
    }
  ]
}
```

---

### Get Product Sales
```http
GET /products/:id/sales
```

**Response (200):**
```json
{
  "product_id": 1,
  "product_name": "Enterprise License",
  "total_sales": 45000.00,
  "units_sold": 4,
  "revenue_percentage": 3.6
}
```

---

## 🎯 Target Endpoints

### Get All Targets
```http
GET /targets?month=2024-05
```

**Query Parameters:**
- `month` (optional): YYYY-MM format
- `sales_rep_id` (optional): Filter by sales rep

**Response (200):**
```json
{
  "total": 5,
  "data": [
    {
      "id": 1,
      "sales_rep_id": 2,
      "month": "2024-05",
      "target_amount": 250000.00,
      "achieved_amount": 200000.00,
      "achievement_percentage": 80.0,
      "status": "in_progress",
      "created_at": "2024-05-01T00:00:00"
    }
  ]
}
```

---

### Update Target Achievement
```http
PUT /targets/:id
```

**Request Body:**
```json
{
  "achieved_amount": 225000.00,
  "status": "completed"
}
```

**Response (200):**
```json
{
  "message": "Target updated successfully",
  "achievement_percentage": 90.0
}
```

---

## 📈 Analytics Endpoints

### Get Sales Forecasting
```http
GET /analytics/forecasting?months=6&method=moving_average
```

**Query Parameters:**
- `months` (default: 6): Number of months to forecast
- `method` (default: moving_average): Forecasting method

**Response (200):**
```json
{
  "forecast_method": "moving_average",
  "historical_data": {
    "2024-01": 450000.00,
    "2024-02": 425000.00,
    "2024-03": 500000.00,
    "2024-04": 480000.00,
    "2024-05": 510000.00
  },
  "forecast": {
    "2024-06": 485000.00,
    "2024-07": 495000.00,
    "2024-08": 505000.00,
    "2024-09": 515000.00,
    "2024-10": 525000.00,
    "2024-11": 535000.00
  }
}
```

---

### Get Trend Analysis
```http
GET /analytics/trends?period=monthly
```

**Query Parameters:**
- `period` (default: monthly): daily, weekly, or monthly

**Response (200):**
```json
{
  "period": "monthly",
  "data": [
    {
      "period": "2024-01",
      "revenue": 450000.00,
      "growth_rate": 0.0,
      "trend": "stable"
    },
    {
      "period": "2024-02",
      "revenue": 425000.00,
      "growth_rate": -5.56,
      "trend": "down"
    },
    {
      "period": "2024-03",
      "revenue": 500000.00,
      "growth_rate": 17.65,
      "trend": "up"
    }
  ]
}
```

---

### Detect Anomalies
```http
GET /analytics/anomalies?contamination=0.05
```

**Response (200):**
```json
{
  "anomaly_count": 3,
  "anomalies": [
    {
      "id": 45,
      "date": "2024-05-05T10:30:00",
      "amount": 95000.00,
      "reason": "Unusually high transaction"
    }
  ]
}
```

---

## 📥 Export Endpoints

### Export to Excel
```http
POST /export/excel
```

**Request Body:**
```json
{
  "report_type": "sales",
  "start_date": "2024-01-01",
  "end_date": "2024-05-13",
  "include_charts": true
}
```

**Response (200):**
```json
{
  "file_url": "/downloads/sales_report_20240513.xlsx",
  "message": "Report generated successfully"
}
```

---

### Export to PDF
```http
POST /export/pdf
```

**Request Body:**
```json
{
  "report_type": "customer_analysis",
  "include_charts": true
}
```

**Response (200):**
```json
{
  "file_url": "/downloads/customer_report_20240513.pdf",
  "message": "Report generated successfully"
}
```

---

## ❌ Error Responses

### 400 Bad Request
```json
{
  "error": "Invalid parameters",
  "details": "Start date must be before end date"
}
```

### 401 Unauthorized
```json
{
  "error": "Unauthorized",
  "message": "Invalid or missing authentication token"
}
```

### 404 Not Found
```json
{
  "error": "Resource not found",
  "resource": "Sale #999"
}
```

### 500 Internal Server Error
```json
{
  "error": "Internal server error",
  "message": "An unexpected error occurred"
}
```

---

## 🔄 Rate Limiting

- **Limit:** 100 requests per hour
- **Header:** `X-RateLimit-Remaining`

---

## 📚 Usage Examples

### cURL
```bash
# Get sales overview
curl -H "Authorization: Bearer YOUR_TOKEN" \
  http://localhost:5000/api/v1/sales/overview

# Create a sale
curl -X POST \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"customer_id": 10, "product_id": 5, "quantity": 5}' \
  http://localhost:5000/api/v1/sales
```

### Python Requests
```python
import requests

headers = {
    'Authorization': 'Bearer YOUR_TOKEN',
    'Content-Type': 'application/json'
}

# Get sales overview
response = requests.get(
    'http://localhost:5000/api/v1/sales/overview',
    headers=headers
)
print(response.json())

# Create sale
data = {
    'customer_id': 10,
    'product_id': 5,
    'quantity': 5,
    'unit_price': 1000.00
}
response = requests.post(
    'http://localhost:5000/api/v1/sales',
    json=data,
    headers=headers
)
print(response.json())
```

### JavaScript Fetch
```javascript
const headers = {
    'Authorization': 'Bearer YOUR_TOKEN',
    'Content-Type': 'application/json'
};

// Get sales overview
fetch('http://localhost:5000/api/v1/sales/overview', { headers })
    .then(res => res.json())
    .then(data => console.log(data));

// Create sale
const saleData = {
    customer_id: 10,
    product_id: 5,
    quantity: 5,
    unit_price: 1000.00
};

fetch('http://localhost:5000/api/v1/sales', {
    method: 'POST',
    headers,
    body: JSON.stringify(saleData)
})
.then(res => res.json())
.then(data => console.log(data));
```

---

**API Version:** v1  
**Last Updated:** May 13, 2024
