import React, { useState, useEffect } from 'react';
import { 
  Box, 
  Card, 
  CardContent, 
  Typography, 
  Grid, 
  CircularProgress,
  Paper
} from '@mui/material';
import { LineChart, Line, BarChart, Bar, PieChart, Pie, Cell, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';
import axios from 'axios';

const SalesOverview = () => {
  const [salesData, setSalesData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    fetchSalesData();
  }, []);

  const fetchSalesData = async () => {
    try {
      setLoading(true);
      const response = await axios.get('http://localhost:5000/api/v1/sales/overview');
      setSalesData(response.data);
      setError(null);
    } catch (err) {
      setError('Failed to fetch sales data');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <Box sx={{ display: 'flex', justifyContent: 'center', alignItems: 'center', height: '400px' }}>
        <CircularProgress />
      </Box>
    );
  }

  const COLORS = ['#0088FE', '#00C49F', '#FFBB28', '#FF8042', '#FF6B9D'];

  // Sample data for charts
  const monthlyData = [
    { month: 'Jan', revenue: 4000, target: 4500 },
    { month: 'Feb', revenue: 3000, target: 4500 },
    { month: 'Mar', revenue: 2000, target: 4500 },
    { month: 'Apr', revenue: 2780, target: 4500 },
    { month: 'May', revenue: 1890, target: 4500 },
    { month: 'Jun', revenue: 2390, target: 4500 },
    { month: 'Jul', revenue: 3490, target: 4500 },
  ];

  const regionData = salesData?.sales_by_region?.map(r => ({
    name: r.region || 'Unknown',
    value: r.total
  })) || [];

  return (
    <Box sx={{ pb: 4 }}>
      <Typography variant="h4" component="h1" sx={{ mb: 3, fontWeight: 'bold' }}>
        📊 Sales Performance Dashboard
      </Typography>

      {error && (
        <Card sx={{ mb: 3, backgroundColor: '#ffebee' }}>
          <CardContent>
            <Typography color="error">{error}</Typography>
          </CardContent>
        </Card>
      )}

      {/* KPI Cards */}
      <Grid container spacing={3} sx={{ mb: 4 }}>
        <Grid item xs={12} sm={6} md={3}>
          <Card>
            <CardContent>
              <Typography color="textSecondary" gutterBottom>
                Total Revenue
              </Typography>
              <Typography variant="h5" sx={{ fontWeight: 'bold', color: '#1976d2' }}>
                ${(salesData?.total_sales || 0).toLocaleString('en-US', { maximumFractionDigits: 0 })}
              </Typography>
              <Typography variant="body2" color="textSecondary" sx={{ mt: 1 }}>
                ↑ 12.5% from last month
              </Typography>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} sm={6} md={3}>
          <Card>
            <CardContent>
              <Typography color="textSecondary" gutterBottom>
                Total Transactions
              </Typography>
              <Typography variant="h5" sx={{ fontWeight: 'bold', color: '#00C49F' }}>
                {salesData?.total_transactions || 0}
              </Typography>
              <Typography variant="body2" color="textSecondary" sx={{ mt: 1 }}>
                ↑ 8.2% from last month
              </Typography>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} sm={6} md={3}>
          <Card>
            <CardContent>
              <Typography color="textSecondary" gutterBottom>
                Avg Order Value
              </Typography>
              <Typography variant="h5" sx={{ fontWeight: 'bold', color: '#FFBB28' }}>
                ${(salesData?.average_transaction || 0).toLocaleString('en-US', { maximumFractionDigits: 2 })}
              </Typography>
              <Typography variant="body2" color="textSecondary" sx={{ mt: 1 }}>
                ↓ 2.1% from last month
              </Typography>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} sm={6} md={3}>
          <Card>
            <CardContent>
              <Typography color="textSecondary" gutterBottom>
                Conversion Rate
              </Typography>
              <Typography variant="h5" sx={{ fontWeight: 'bold', color: '#FF8042' }}>
                3.2%
              </Typography>
              <Typography variant="body2" color="textSecondary" sx={{ mt: 1 }}>
                ↑ 0.5% from last month
              </Typography>
            </CardContent>
          </Card>
        </Grid>
      </Grid>

      {/* Charts */}
      <Grid container spacing={3}>
        {/* Revenue Trend */}
        <Grid item xs={12} md={8}>
          <Card>
            <CardContent>
              <Typography variant="h6" sx={{ mb: 2, fontWeight: 'bold' }}>
                Revenue Trend (Monthly)
              </Typography>
              <ResponsiveContainer width="100%" height={300}>
                <LineChart data={monthlyData}>
                  <CartesianGrid strokeDasharray="3 3" />
                  <XAxis dataKey="month" />
                  <YAxis />
                  <Tooltip 
                    formatter={(value) => `$${value.toLocaleString()}`}
                    contentStyle={{ backgroundColor: '#f5f5f5', border: '1px solid #ddd' }}
                  />
                  <Legend />
                  <Line 
                    type="monotone" 
                    dataKey="revenue" 
                    stroke="#1976d2" 
                    strokeWidth={2}
                    dot={{ fill: '#1976d2' }}
                  />
                  <Line 
                    type="monotone" 
                    dataKey="target" 
                    stroke="#FF8042" 
                    strokeWidth={2}
                    strokeDasharray="5 5"
                    dot={{ fill: '#FF8042' }}
                  />
                </LineChart>
              </ResponsiveContainer>
            </CardContent>
          </Card>
        </Grid>

        {/* Sales by Region */}
        <Grid item xs={12} md={4}>
          <Card>
            <CardContent>
              <Typography variant="h6" sx={{ mb: 2, fontWeight: 'bold' }}>
                Sales by Region
              </Typography>
              {regionData.length > 0 ? (
                <ResponsiveContainer width="100%" height={300}>
                  <PieChart>
                    <Pie
                      data={regionData}
                      cx="50%"
                      cy="50%"
                      labelLine={false}
                      label={(entry) => `${entry.name}: $${(entry.value / 1000).toFixed(0)}k`}
                      outerRadius={100}
                      fill="#8884d8"
                      dataKey="value"
                    >
                      {regionData.map((entry, index) => (
                        <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                      ))}
                    </Pie>
                    <Tooltip formatter={(value) => `$${value.toLocaleString()}`} />
                  </PieChart>
                </ResponsiveContainer>
              ) : (
                <Typography color="textSecondary">No region data available</Typography>
              )}
            </CardContent>
          </Card>
        </Grid>

        {/* Top Products */}
        <Grid item xs={12} md={6}>
          <Card>
            <CardContent>
              <Typography variant="h6" sx={{ mb: 2, fontWeight: 'bold' }}>
                Top 5 Products
              </Typography>
              <ResponsiveContainer width="100%" height={300}>
                <BarChart
                  data={[
                    { product: 'Product A', sales: 4000 },
                    { product: 'Product B', sales: 3000 },
                    { product: 'Product C', sales: 2800 },
                    { product: 'Product D', sales: 2300 },
                    { product: 'Product E', sales: 1890 },
                  ]}
                >
                  <CartesianGrid strokeDasharray="3 3" />
                  <XAxis dataKey="product" />
                  <YAxis />
                  <Tooltip formatter={(value) => `$${value.toLocaleString()}`} />
                  <Bar dataKey="sales" fill="#00C49F" />
                </BarChart>
              </ResponsiveContainer>
            </CardContent>
          </Card>
        </Grid>

        {/* Team Performance */}
        <Grid item xs={12} md={6}>
          <Card>
            <CardContent>
              <Typography variant="h6" sx={{ mb: 2, fontWeight: 'bold' }}>
                Top Sales Reps
              </Typography>
              <Box>
                {['John Smith', 'Sarah Johnson', 'Mike Davis', 'Emily Brown', 'Alex Wilson'].map((rep, idx) => (
                  <Box key={idx} sx={{ mb: 2 }}>
                    <Box sx={{ display: 'flex', justifyContent: 'space-between', mb: 0.5 }}>
                      <Typography variant="body2">{rep}</Typography>
                      <Typography variant="body2" sx={{ fontWeight: 'bold' }}>${((idx + 1) * 50000).toLocaleString()}</Typography>
                    </Box>
                    <Box sx={{ 
                      backgroundColor: '#e0e0e0', 
                      height: 8, 
                      borderRadius: 4,
                      overflow: 'hidden'
                    }}>
                      <Box sx={{
                        backgroundColor: '#1976d2',
                        height: '100%',
                        width: `${((6 - idx) / 6) * 100}%`,
                        transition: 'width 0.3s ease'
                      }} />
                    </Box>
                  </Box>
                ))}
              </Box>
            </CardContent>
          </Card>
        </Grid>
      </Grid>
    </Box>
  );
};

export default SalesOverview;
