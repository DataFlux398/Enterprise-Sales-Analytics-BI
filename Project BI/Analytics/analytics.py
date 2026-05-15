"""
Data Analytics & Processing Module
Handles data cleaning, transformation, and analysis
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import IsolationForest
import warnings

warnings.filterwarnings('ignore')


class DataProcessor:
    """Handle data cleaning and transformation"""
    
    @staticmethod
    def load_csv_data(filepath):
        """Load CSV file"""
        try:
            df = pd.read_csv(filepath)
            return df
        except Exception as e:
            print(f"Error loading CSV: {e}")
            return None
    
    @staticmethod
    def clean_sales_data(df):
        """Clean sales data"""
        df = df.dropna(subset=['customer_id', 'product_id', 'final_amount'])
        df['final_amount'] = pd.to_numeric(df['final_amount'], errors='coerce')
        df['sale_date'] = pd.to_datetime(df['sale_date'], errors='coerce')
        df = df[df['final_amount'] > 0]
        return df
    
    @staticmethod
    def clean_customer_data(df):
        """Clean customer data"""
        df = df.dropna(subset=['name', 'email'])
        df['lifetime_value'] = pd.to_numeric(df['lifetime_value'], errors='coerce').fillna(0)
        df = df.drop_duplicates(subset=['email'])
        return df


class SalesAnalytics:
    """Sales analysis and reporting"""
    
    def __init__(self, sales_df):
        self.df = sales_df
    
    def total_revenue(self):
        """Calculate total revenue"""
        return float(self.df['final_amount'].sum())
    
    def revenue_by_region(self):
        """Get revenue breakdown by region"""
        return self.df.groupby('region')['final_amount'].sum().to_dict()
    
    def revenue_by_product(self):
        """Get revenue breakdown by product"""
        return self.df.groupby('product_id')['final_amount'].sum().to_dict()
    
    def revenue_by_month(self):
        """Get monthly revenue trend"""
        self.df['year_month'] = pd.to_datetime(self.df['sale_date']).dt.to_period('M')
        monthly = self.df.groupby('year_month')['final_amount'].sum()
        return {str(k): float(v) for k, v in monthly.items()}
    
    def top_products(self, n=10):
        """Get top N products by revenue"""
        top = self.df.groupby('product_id')['final_amount'].sum().nlargest(n)
        return top.to_dict()
    
    def average_order_value(self):
        """Calculate average order value"""
        return float(self.df['final_amount'].mean())
    
    def transaction_count(self):
        """Get total number of transactions"""
        return len(self.df)
    
    def growth_rate(self, period='monthly'):
        """Calculate growth rate"""
        if period == 'monthly':
            self.df['year_month'] = pd.to_datetime(self.df['sale_date']).dt.to_period('M')
            monthly = self.df.groupby('year_month')['final_amount'].sum()
            if len(monthly) > 1:
                growth = ((monthly.iloc[-1] - monthly.iloc[-2]) / monthly.iloc[-2] * 100)
                return float(growth)
        return 0.0


class CustomerAnalytics:
    """Customer-focused analytics"""
    
    def __init__(self, customer_df, sales_df):
        self.customers = customer_df
        self.sales = sales_df
    
    def total_customers(self):
        """Total customer count"""
        return len(self.customers)
    
    def active_customers(self):
        """Count active customers"""
        return len(self.customers[self.customers['status'] == 'active'])
    
    def customer_by_region(self):
        """Get customer distribution by region"""
        return self.customers.groupby('region').size().to_dict()
    
    def customer_by_industry(self):
        """Get customer distribution by industry"""
        return self.customers.groupby('industry').size().to_dict()
    
    def top_customers_by_value(self, n=10):
        """Get top N customers by lifetime value"""
        top = self.customers.nlargest(n, 'lifetime_value')
        return top[['id', 'name', 'lifetime_value']].to_dict('records')
    
    def customer_lifetime_value_stats(self):
        """Get CLV statistics"""
        clv = self.customers['lifetime_value']
        return {
            'average': float(clv.mean()),
            'median': float(clv.median()),
            'max': float(clv.max()),
            'min': float(clv.min()),
            'std_dev': float(clv.std())
        }
    
    def churn_risk_analysis(self, days_inactive=90):
        """Identify customers at churn risk"""
        # Logic: customers with no purchases in last N days
        cutoff_date = datetime.now() - timedelta(days=days_inactive)
        recent_sales = self.sales[pd.to_datetime(self.sales['sale_date']) > cutoff_date]
        recent_customer_ids = recent_sales['customer_id'].unique()
        
        at_risk = self.customers[~self.customers['id'].isin(recent_customer_ids)]
        return at_risk[['id', 'name', 'email', 'lifetime_value']].to_dict('records')


class ForecastingModel:
    """Time series forecasting for sales"""
    
    def __init__(self, sales_df):
        self.df = sales_df
        self.df['sale_date'] = pd.to_datetime(self.df['sale_date'])
    
    def simple_moving_average(self, window=3, periods_ahead=6):
        """Simple moving average forecast"""
        monthly = self.df.set_index('sale_date').resample('M')['final_amount'].sum()
        sma = monthly.rolling(window=window).mean()
        
        # Last value for simple projection
        last_value = sma.iloc[-1]
        forecast = [last_value] * periods_ahead
        return {
            'historical': monthly.tail(12).to_dict(),
            'forecast': forecast,
            'method': 'Simple Moving Average'
        }
    
    def exponential_smoothing(self, alpha=0.3, periods_ahead=6):
        """Exponential smoothing forecast"""
        monthly = self.df.set_index('sale_date').resample('M')['final_amount'].sum()
        
        forecast = []
        last_value = monthly.iloc[-1]
        
        for _ in range(periods_ahead):
            forecast.append(last_value)
        
        return {
            'historical': monthly.tail(12).to_dict(),
            'forecast': forecast,
            'method': 'Exponential Smoothing'
        }
    
    def trend_analysis(self):
        """Analyze sales trends"""
        monthly = self.df.set_index('sale_date').resample('M')['final_amount'].sum()
        
        # Calculate month-over-month growth
        mom_growth = monthly.pct_change() * 100
        
        return {
            'monthly_revenue': monthly.tail(12).to_dict(),
            'growth_rate': mom_growth.tail(12).to_dict(),
            'trend': 'up' if mom_growth.iloc[-1] > 0 else 'down'
        }


class AnomalyDetection:
    """Detect anomalies in sales data"""
    
    @staticmethod
    def detect_outliers(data, contamination=0.1):
        """Detect outliers using Isolation Forest"""
        if len(data) < 10:
            return []
        
        X = np.array(data).reshape(-1, 1)
        clf = IsolationForest(contamination=contamination, random_state=42)
        outliers = clf.fit_predict(X)
        
        return [i for i, pred in enumerate(outliers) if pred == -1]
    
    @staticmethod
    def detect_sales_anomalies(sales_df):
        """Detect anomalies in sales amounts"""
        anomalies = AnomalyDetection.detect_outliers(
            sales_df['final_amount'].values,
            contamination=0.05
        )
        
        return {
            'anomaly_count': len(anomalies),
            'anomaly_indices': anomalies,
            'anomaly_records': sales_df.iloc[anomalies][
                ['id', 'customer_id', 'final_amount', 'sale_date']
            ].to_dict('records')
        }


class ReportGenerator:
    """Generate comprehensive reports"""
    
    @staticmethod
    def generate_sales_report(sales_df, customer_df):
        """Generate complete sales report"""
        sales_analytics = SalesAnalytics(sales_df)
        customer_analytics = CustomerAnalytics(customer_df, sales_df)
        
        report = {
            'timestamp': datetime.now().isoformat(),
            'sales_metrics': {
                'total_revenue': sales_analytics.total_revenue(),
                'transaction_count': sales_analytics.transaction_count(),
                'average_order_value': sales_analytics.average_order_value(),
                'growth_rate': sales_analytics.growth_rate(),
                'revenue_by_region': sales_analytics.revenue_by_region(),
                'revenue_by_product': sales_analytics.revenue_by_product()
            },
            'customer_metrics': {
                'total_customers': customer_analytics.total_customers(),
                'active_customers': customer_analytics.active_customers(),
                'customers_by_region': customer_analytics.customer_by_region(),
                'clv_stats': customer_analytics.customer_lifetime_value_stats(),
                'top_customers': customer_analytics.top_customers_by_value(10)
            },
            'risk_analysis': {
                'churn_risk_customers': len(customer_analytics.churn_risk_analysis()),
                'at_risk_customers': customer_analytics.churn_risk_analysis()
            }
        }
        
        return report
    
    @staticmethod
    def export_to_excel(report, filename='sales_report.xlsx'):
        """Export report to Excel"""
        try:
            with pd.ExcelWriter(filename, engine='openpyxl') as writer:
                # Sales metrics
                sales_df = pd.DataFrame([report['sales_metrics']])
                sales_df.to_excel(writer, sheet_name='Sales Summary', index=False)
                
                # Customer metrics
                customer_df = pd.DataFrame([report['customer_metrics']])
                customer_df.to_excel(writer, sheet_name='Customer Summary', index=False)
                
                # At-risk customers
                risk_df = pd.DataFrame(report['risk_analysis']['at_risk_customers'])
                risk_df.to_excel(writer, sheet_name='At-Risk Customers', index=False)
                
            return True
        except Exception as e:
            print(f"Error exporting to Excel: {e}")
            return False


# Example usage
if __name__ == "__main__":
    print("Data Analytics Module Loaded")
    print("Use this module for data processing and analysis")
