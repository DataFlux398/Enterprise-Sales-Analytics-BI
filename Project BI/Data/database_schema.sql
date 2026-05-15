-- Enterprise Sales & Analytics BI Database Schema
-- PostgreSQL

-- ============================================================================
-- USERS TABLE
-- ============================================================================

CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(80) UNIQUE NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    role VARCHAR(50) DEFAULT 'user',
    first_name VARCHAR(50),
    last_name VARCHAR(50),
    department VARCHAR(100),
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_users_role ON users(role);

-- ============================================================================
-- CUSTOMERS TABLE
-- ============================================================================

CREATE TABLE IF NOT EXISTS customers (
    id SERIAL PRIMARY KEY,
    name VARCHAR(120) NOT NULL,
    email VARCHAR(120) UNIQUE,
    phone VARCHAR(20),
    company VARCHAR(120),
    industry VARCHAR(100),
    region VARCHAR(50),
    city VARCHAR(100),
    country VARCHAR(100),
    status VARCHAR(50) DEFAULT 'active',
    lifetime_value DECIMAL(12, 2) DEFAULT 0,
    purchase_count INT DEFAULT 0,
    last_purchase_date TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_customers_email ON customers(email);
CREATE INDEX idx_customers_region ON customers(region);
CREATE INDEX idx_customers_status ON customers(status);
CREATE INDEX idx_customers_lifetime_value ON customers(lifetime_value);

-- ============================================================================
-- PRODUCTS TABLE
-- ============================================================================

CREATE TABLE IF NOT EXISTS products (
    id SERIAL PRIMARY KEY,
    name VARCHAR(120) NOT NULL UNIQUE,
    description TEXT,
    category VARCHAR(100),
    subcategory VARCHAR(100),
    price DECIMAL(10, 2) NOT NULL,
    cost DECIMAL(10, 2),
    stock_quantity INT DEFAULT 0,
    reorder_level INT DEFAULT 10,
    supplier_id INT,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_products_category ON products(category);
CREATE INDEX idx_products_is_active ON products(is_active);
CREATE INDEX idx_products_name ON products(name);

-- ============================================================================
-- SALES TABLE
-- ============================================================================

CREATE TABLE IF NOT EXISTS sales (
    id SERIAL PRIMARY KEY,
    customer_id INT NOT NULL,
    product_id INT NOT NULL,
    sales_rep_id INT,
    quantity INT NOT NULL,
    unit_price DECIMAL(10, 2) NOT NULL,
    total_amount DECIMAL(12, 2) NOT NULL,
    discount DECIMAL(10, 2) DEFAULT 0,
    discount_percentage DECIMAL(5, 2) DEFAULT 0,
    final_amount DECIMAL(12, 2) NOT NULL,
    status VARCHAR(50) DEFAULT 'completed',
    sale_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    region VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (customer_id) REFERENCES customers(id),
    FOREIGN KEY (product_id) REFERENCES products(id),
    FOREIGN KEY (sales_rep_id) REFERENCES users(id)
);

CREATE INDEX idx_sales_customer_id ON sales(customer_id);
CREATE INDEX idx_sales_product_id ON sales(product_id);
CREATE INDEX idx_sales_sales_rep_id ON sales(sales_rep_id);
CREATE INDEX idx_sales_sale_date ON sales(sale_date);
CREATE INDEX idx_sales_region ON sales(region);
CREATE INDEX idx_sales_status ON sales(status);

-- ============================================================================
-- TARGETS TABLE
-- ============================================================================

CREATE TABLE IF NOT EXISTS targets (
    id SERIAL PRIMARY KEY,
    sales_rep_id INT NOT NULL,
    month VARCHAR(7),
    target_amount DECIMAL(12, 2) NOT NULL,
    achieved_amount DECIMAL(12, 2) DEFAULT 0,
    status VARCHAR(50) DEFAULT 'in_progress',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (sales_rep_id) REFERENCES users(id)
);

CREATE INDEX idx_targets_sales_rep_id ON targets(sales_rep_id);
CREATE INDEX idx_targets_month ON targets(month);

-- ============================================================================
-- ORDERS TABLE
-- ============================================================================

CREATE TABLE IF NOT EXISTS orders (
    id SERIAL PRIMARY KEY,
    order_number VARCHAR(50) UNIQUE NOT NULL,
    customer_id INT NOT NULL,
    sales_rep_id INT,
    order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    delivery_date TIMESTAMP,
    total_amount DECIMAL(12, 2),
    status VARCHAR(50) DEFAULT 'pending',
    payment_status VARCHAR(50) DEFAULT 'unpaid',
    shipping_address TEXT,
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (customer_id) REFERENCES customers(id),
    FOREIGN KEY (sales_rep_id) REFERENCES users(id)
);

CREATE INDEX idx_orders_customer_id ON orders(customer_id);
CREATE INDEX idx_orders_order_date ON orders(order_date);
CREATE INDEX idx_orders_status ON orders(status);

-- ============================================================================
-- ORDER ITEMS TABLE
-- ============================================================================

CREATE TABLE IF NOT EXISTS order_items (
    id SERIAL PRIMARY KEY,
    order_id INT NOT NULL,
    product_id INT NOT NULL,
    quantity INT NOT NULL,
    unit_price DECIMAL(10, 2) NOT NULL,
    line_total DECIMAL(12, 2),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (order_id) REFERENCES orders(id),
    FOREIGN KEY (product_id) REFERENCES products(id)
);

CREATE INDEX idx_order_items_order_id ON order_items(order_id);
CREATE INDEX idx_order_items_product_id ON order_items(product_id);

-- ============================================================================
-- TEAMS TABLE
-- ============================================================================

CREATE TABLE IF NOT EXISTS teams (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE,
    description TEXT,
    manager_id INT,
    region VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (manager_id) REFERENCES users(id)
);

CREATE INDEX idx_teams_region ON teams(region);

-- ============================================================================
-- TEAM MEMBERS TABLE
-- ============================================================================

CREATE TABLE IF NOT EXISTS team_members (
    id SERIAL PRIMARY KEY,
    team_id INT NOT NULL,
    user_id INT NOT NULL,
    role VARCHAR(50),
    joined_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (team_id) REFERENCES teams(id),
    FOREIGN KEY (user_id) REFERENCES users(id),
    UNIQUE(team_id, user_id)
);

-- ============================================================================
-- ANALYTICS SUMMARY TABLE
-- ============================================================================

CREATE TABLE IF NOT EXISTS analytics_summary (
    id SERIAL PRIMARY KEY,
    date DATE NOT NULL UNIQUE,
    total_revenue DECIMAL(12, 2),
    total_transactions INT,
    total_customers INT,
    new_customers INT,
    avg_order_value DECIMAL(10, 2),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_analytics_summary_date ON analytics_summary(date);

-- ============================================================================
-- SAMPLE DATA INSERTION
-- ============================================================================

-- Insert sample users (sales reps)
INSERT INTO users (username, email, password_hash, role, first_name, last_name, department) VALUES
('john_smith', 'john.smith@company.com', 'hashed_password_1', 'sales_rep', 'John', 'Smith', 'Sales'),
('sarah_johnson', 'sarah.johnson@company.com', 'hashed_password_2', 'sales_rep', 'Sarah', 'Johnson', 'Sales'),
('mike_davis', 'mike.davis@company.com', 'hashed_password_3', 'sales_rep', 'Mike', 'Davis', 'Sales'),
('emily_brown', 'emily.brown@company.com', 'hashed_password_4', 'sales_manager', 'Emily', 'Brown', 'Sales'),
('alex_wilson', 'alex.wilson@company.com', 'hashed_password_5', 'sales_rep', 'Alex', 'Wilson', 'Sales')
ON CONFLICT DO NOTHING;

-- ============================================================================
-- VIEWS
-- ============================================================================

CREATE OR REPLACE VIEW v_monthly_sales AS
SELECT 
    DATE_TRUNC('month', sale_date)::date AS month,
    region,
    COUNT(*) as transaction_count,
    SUM(final_amount) as total_revenue,
    AVG(final_amount) as avg_order_value
FROM sales
GROUP BY DATE_TRUNC('month', sale_date), region;

CREATE OR REPLACE VIEW v_customer_analysis AS
SELECT 
    c.id,
    c.name,
    c.email,
    c.region,
    COUNT(s.id) as purchase_count,
    SUM(s.final_amount) as total_spent,
    MAX(s.sale_date) as last_purchase,
    AVG(s.final_amount) as avg_purchase
FROM customers c
LEFT JOIN sales s ON c.id = s.customer_id
GROUP BY c.id, c.name, c.email, c.region;

CREATE OR REPLACE VIEW v_sales_rep_performance AS
SELECT 
    u.id,
    u.first_name || ' ' || u.last_name as sales_rep_name,
    COUNT(s.id) as sales_count,
    SUM(s.final_amount) as total_sales,
    AVG(s.final_amount) as avg_sale,
    COUNT(DISTINCT s.customer_id) as customer_count
FROM users u
LEFT JOIN sales s ON u.id = s.sales_rep_id
WHERE u.role IN ('sales_rep', 'sales_manager')
GROUP BY u.id, u.first_name, u.last_name;

-- ============================================================================
-- FUNCTIONS
-- ============================================================================

CREATE OR REPLACE FUNCTION update_customer_lifetime_value()
RETURNS TRIGGER AS $$
BEGIN
    UPDATE customers
    SET lifetime_value = (
        SELECT SUM(final_amount) FROM sales WHERE customer_id = NEW.customer_id
    )
    WHERE id = NEW.customer_id;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

-- Create trigger
DROP TRIGGER IF EXISTS trigger_update_customer_ltv ON sales;
CREATE TRIGGER trigger_update_customer_ltv
AFTER INSERT ON sales
FOR EACH ROW
EXECUTE FUNCTION update_customer_lifetime_value();

-- ============================================================================
-- COMMENTS
-- ============================================================================

COMMENT ON TABLE sales IS 'All sales transactions';
COMMENT ON TABLE customers IS 'Customer information and contact details';
COMMENT ON TABLE products IS 'Product catalog and inventory';
COMMENT ON TABLE users IS 'System users and sales representatives';
COMMENT ON TABLE targets IS 'Sales targets and performance goals';
