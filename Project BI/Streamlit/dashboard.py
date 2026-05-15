"""
Streamlit Interactive Sales Analytics Dashboard
Real-time analytics and visualizations
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import requests

# Page Configuration
st.set_page_config(
    page_title="Enterprise Sales Analytics BI",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .metric-card {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
    }
    .header-title {
        color: #1976d2;
        font-size: 2.5em;
        font-weight: bold;
        margin-bottom: 20px;
    }
</style>
""", unsafe_allow_html=True)

# ============================================================================
# SAMPLE DATA GENERATION
# ============================================================================

@st.cache_data
def generate_sample_data():
    """Generate sample data for demonstration"""
    np.random.seed(42)
    
    # Sales data
    dates = pd.date_range(start='2023-01-01', end='2024-05-13', freq='D')
    sales_data = pd.DataFrame({
        'date': dates,
        'revenue': np.random.randint(5000, 50000, len(dates)),
        'transactions': np.random.randint(10, 100, len(dates)),
        'region': np.random.choice(['North', 'South', 'East', 'West'], len(dates)),
        'product_category': np.random.choice(['Electronics', 'Software', 'Services', 'Hardware'], len(dates))
    })
    
    # Customer data
    customers = pd.DataFrame({
        'customer_id': range(1, 501),
        'name': [f'Customer {i}' for i in range(1, 501)],
        'region': np.random.choice(['North', 'South', 'East', 'West'], 500),
        'lifetime_value': np.random.randint(5000, 500000, 500),
        'churn_risk': np.random.choice(['Low', 'Medium', 'High'], 500),
        'industry': np.random.choice(['Tech', 'Finance', 'Healthcare', 'Retail'], 500)
    })
    
    return sales_data, customers

# ============================================================================
# MAIN APP
# ============================================================================

def main():
    # Header
    st.markdown('<div class="header-title">📊 Enterprise Sales & Analytics BI Dashboard</div>', unsafe_allow_html=True)
    st.markdown("Real-time Sales Performance Monitoring & Analytics")
    st.divider()
    
    # Load data
    sales_df, customers_df = generate_sample_data()
    
    # Sidebar
    with st.sidebar:
        st.header("⚙️ Dashboard Controls")
        st.divider()
        
        page = st.radio(
            "Select View:",
            ["🏠 Overview", "👥 Customers", "📈 Forecasting", "🎯 Targets", "📊 Analytics"]
        )
        
        # Date range selector
        st.subheader("Date Range")
        col1, col2 = st.columns(2)
        with col1:
            start_date = st.date_input("Start Date", value=datetime(2024, 1, 1))
        with col2:
            end_date = st.date_input("End Date", value=datetime(2024, 5, 13))
        
        # Region filter
        st.subheader("Filters")
        selected_regions = st.multiselect(
            "Select Regions:",
            options=sales_df['region'].unique(),
            default=sales_df['region'].unique()
        )
        
        st.divider()
        st.markdown("**Dashboard Version:** 1.0.0")
        st.markdown("**Last Updated:** May 13, 2024")
    
    # Filter data
    filtered_sales = sales_df[
        (sales_df['date'].dt.date >= start_date) &
        (sales_df['date'].dt.date <= end_date) &
        (sales_df['region'].isin(selected_regions))
    ]
    
    # ============================================================================
    # PAGE: OVERVIEW
    # ============================================================================
    
    if page == "🏠 Overview":
        # Key Metrics
        col1, col2, col3, col4 = st.columns(4)
        
        total_revenue = filtered_sales['revenue'].sum()
        total_transactions = filtered_sales['transactions'].sum()
        avg_order_value = total_revenue / total_transactions if total_transactions > 0 else 0
        growth_rate = 12.5  # Sample data
        
        with col1:
            st.metric(
                label="💰 Total Revenue",
                value=f"${total_revenue:,.0f}",
                delta=f"+{growth_rate}% from last month"
            )
        
        with col2:
            st.metric(
                label="📦 Total Transactions",
                value=f"{total_transactions:,.0f}",
                delta="+8.2% from last month"
            )
        
        with col3:
            st.metric(
                label="📊 Avg Order Value",
                value=f"${avg_order_value:,.2f}",
                delta="-2.1% from last month"
            )
        
        with col4:
            st.metric(
                label="✅ Conversion Rate",
                value="3.2%",
                delta="+0.5% from last month"
            )
        
        st.divider()
        
        # Charts
        col1, col2 = st.columns(2)
        
        with col1:
            # Daily Revenue Trend
            st.subheader("📈 Daily Revenue Trend")
            daily_revenue = filtered_sales.groupby('date')['revenue'].sum().reset_index()
            fig = px.line(
                daily_revenue,
                x='date',
                y='revenue',
                title="Revenue Over Time",
                labels={'revenue': 'Revenue ($)', 'date': 'Date'}
            )
            fig.update_traces(line=dict(color='#1976d2', width=2))
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Revenue by Region
            st.subheader("🗺️ Revenue by Region")
            region_revenue = filtered_sales.groupby('region')['revenue'].sum().reset_index()
            fig = px.pie(
                region_revenue,
                values='revenue',
                names='region',
                title="Sales Distribution by Region",
                color_discrete_sequence=['#1976d2', '#00C49F', '#FFBB28', '#FF8042']
            )
            st.plotly_chart(fig, use_container_width=True)
        
        # Product Performance
        st.subheader("📦 Top Products by Category")
        col1, col2 = st.columns(2)
        
        with col1:
            product_revenue = filtered_sales.groupby('product_category')['revenue'].sum().reset_index()
            product_revenue = product_revenue.sort_values('revenue', ascending=True)
            fig = px.barh(
                product_revenue,
                x='revenue',
                y='product_category',
                title="Revenue by Product Category",
                labels={'revenue': 'Revenue ($)', 'product_category': 'Category'},
                color='revenue',
                color_continuous_scale='Blues'
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Transactions by Region
            st.subheader("Transaction Distribution")
            region_transactions = filtered_sales.groupby('region')['transactions'].sum().reset_index()
            fig = px.bar(
                region_transactions,
                x='region',
                y='transactions',
                title="Transactions by Region",
                labels={'transactions': 'Count', 'region': 'Region'},
                color='transactions',
                color_continuous_scale='Greens'
            )
            st.plotly_chart(fig, use_container_width=True)
    
    # ============================================================================
    # PAGE: CUSTOMERS
    # ============================================================================
    
    elif page == "👥 Customers":
        st.subheader("👥 Customer Analytics")
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Customers", f"{len(customers_df):,}")
        with col2:
            active_customers = len(customers_df[customers_df['churn_risk'] == 'Low'])
            st.metric("Active Customers", f"{active_customers:,}")
        with col3:
            avg_clv = customers_df['lifetime_value'].mean()
            st.metric("Avg Customer Value", f"${avg_clv:,.0f}")
        with col4:
            high_risk = len(customers_df[customers_df['churn_risk'] == 'High'])
            st.metric("At-Risk Customers", f"{high_risk:,}")
        
        st.divider()
        
        # Customer Segmentation
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Churn Risk Distribution")
            churn_dist = customers_df['churn_risk'].value_counts().reset_index()
            churn_dist.columns = ['Risk Level', 'Count']
            fig = px.pie(
                churn_dist,
                values='Count',
                names='Risk Level',
                color_discrete_map={'Low': '#00C49F', 'Medium': '#FFBB28', 'High': '#FF8042'}
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.subheader("Customers by Industry")
            industry_dist = customers_df['industry'].value_counts().reset_index()
            industry_dist.columns = ['Industry', 'Count']
            fig = px.bar(industry_dist, x='Industry', y='Count', color='Count', color_continuous_scale='Blues')
            st.plotly_chart(fig, use_container_width=True)
        
        # Top Customers Table
        st.subheader("📊 Top Customers by Lifetime Value")
        top_customers = customers_df.nlargest(10, 'lifetime_value')[['name', 'company', 'lifetime_value', 'region', 'churn_risk']]
        st.dataframe(
            top_customers.rename(columns={
                'name': 'Name',
                'company': 'Company',
                'lifetime_value': 'Lifetime Value ($)',
                'region': 'Region',
                'churn_risk': 'Risk Level'
            }),
            use_container_width=True,
            hide_index=True
        )
    
    # ============================================================================
    # PAGE: FORECASTING
    # ============================================================================
    
    elif page == "📈 Forecasting":
        st.subheader("📊 Sales Forecasting")
        
        # Generate forecast
        recent_data = filtered_sales.groupby(filtered_sales['date'].dt.to_period('M'))['revenue'].sum()
        
        # Simple forecast (extending last 3 months average)
        forecast_months = 6
        avg_revenue = recent_data.tail(3).mean()
        future_revenues = [avg_revenue * (1 + i * 0.02) for i in range(forecast_months)]
        
        forecast_df = pd.DataFrame({
            'Month': [f'Month +{i+1}' for i in range(forecast_months)],
            'Forecasted Revenue': future_revenues
        })
        
        # Combine with historical
        historical_df = pd.DataFrame({
            'Month': [f'M-{i}' for i in range(3, 0, -1)] + ['Current'],
            'Actual Revenue': recent_data.tail(4).values
        })
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.metric("Forecasted Monthly Average", f"${avg_revenue:,.0f}")
        
        with col2:
            st.metric("6-Month Total Forecast", f"${sum(future_revenues):,.0f}")
        
        st.divider()
        
        # Forecast Chart
        st.subheader("Revenue Forecast (Next 6 Months)")
        fig = go.Figure()
        
        fig.add_trace(go.Scatter(
            x=historical_df['Month'],
            y=historical_df['Actual Revenue'],
            mode='lines+markers',
            name='Actual Revenue',
            line=dict(color='#1976d2', width=2)
        ))
        
        fig.add_trace(go.Scatter(
            x=forecast_df['Month'],
            y=forecast_df['Forecasted Revenue'],
            mode='lines+markers',
            name='Forecasted Revenue',
            line=dict(color='#FF8042', width=2, dash='dash')
        ))
        
        fig.update_layout(
            title="Sales Forecast",
            xaxis_title="Time Period",
            yaxis_title="Revenue ($)",
            hovermode='x unified',
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        st.divider()
        
        # Forecast Table
        st.subheader("Detailed Forecast")
        st.dataframe(
            forecast_df.rename(columns={'Forecasted Revenue': 'Revenue ($)'}),
            use_container_width=True,
            hide_index=True
        )
    
    # ============================================================================
    # PAGE: TARGETS
    # ============================================================================
    
    elif page == "🎯 Targets":
        st.subheader("🎯 Sales Targets & Performance")
        
        # Sample targets data
        targets_data = pd.DataFrame({
            'Sales Rep': ['John Smith', 'Sarah Johnson', 'Mike Davis', 'Emily Brown', 'Alex Wilson'],
            'Target': [250000, 230000, 240000, 220000, 235000],
            'Achieved': [265000, 215000, 235000, 240000, 210000]
        })
        
        targets_data['Achievement %'] = (targets_data['Achieved'] / targets_data['Target'] * 100).round(1)
        targets_data['Status'] = targets_data['Achievement %'].apply(
            lambda x: '✅ On Target' if x >= 80 else '⚠️ Below Target' if x >= 60 else '❌ Critical'
        )
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Total Target", f"${targets_data['Target'].sum():,.0f}")
        with col2:
            st.metric("Total Achieved", f"${targets_data['Achieved'].sum():,.0f}")
        with col3:
            avg_achievement = (targets_data['Achieved'].sum() / targets_data['Target'].sum() * 100)
            st.metric("Overall Achievement", f"{avg_achievement:.1f}%")
        
        st.divider()
        
        # Target vs Actual
        st.subheader("Target vs Actual Performance")
        fig = go.Figure(data=[
            go.Bar(name='Target', x=targets_data['Sales Rep'], y=targets_data['Target'], marker_color='#FFBB28'),
            go.Bar(name='Achieved', x=targets_data['Sales Rep'], y=targets_data['Achieved'], marker_color='#1976d2')
        ])
        fig.update_layout(barmode='group', height=400)
        st.plotly_chart(fig, use_container_width=True)
        
        # Targets Table
        st.subheader("Sales Rep Performance")
        st.dataframe(
            targets_data.rename(columns={
                'Sales Rep': 'Name',
                'Target': 'Target ($)',
                'Achieved': 'Achieved ($)',
                'Achievement %': 'Achievement (%)',
                'Status': 'Status'
            }),
            use_container_width=True,
            hide_index=True
        )
    
    # ============================================================================
    # PAGE: ANALYTICS
    # ============================================================================
    
    elif page == "📊 Analytics":
        st.subheader("📊 Advanced Analytics")
        
        # Correlation Analysis
        st.subheader("Metrics Correlation")
        col1, col2 = st.columns(2)
        
        with col1:
            # Growth Rate
            growth_rate_monthly = filtered_sales.groupby(filtered_sales['date'].dt.to_period('M'))['revenue'].sum()
            growth_pct = growth_rate_monthly.pct_change() * 100
            
            st.metric("Month-over-Month Growth", f"{growth_pct.tail(1).values[0]:.1f}%")
        
        with col2:
            # Volatility
            volatility = filtered_sales.groupby('date')['revenue'].sum().std()
            st.metric("Daily Revenue Volatility", f"${volatility:,.0f}")
        
        st.divider()
        
        # Revenue Distribution
        st.subheader("Revenue Distribution Analysis")
        fig = px.histogram(
            filtered_sales,
            x='revenue',
            nbins=30,
            title="Distribution of Daily Revenue",
            labels={'revenue': 'Revenue ($)'},
            color_discrete_sequence=['#1976d2']
        )
        st.plotly_chart(fig, use_container_width=True)

if __name__ == "__main__":
    main()
