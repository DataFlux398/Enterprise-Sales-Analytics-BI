import React, { useState, useEffect } from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import { ThemeProvider, createTheme } from '@mui/material/styles';
import CssBaseline from '@mui/material/CssBaseline';
import { Container, Box, AppBar, Toolbar, Typography, Button, Drawer, List, ListItem, ListItemIcon, ListItemText } from '@mui/material';
import DashboardIcon from '@mui/icons-material/Dashboard';
import AnalyticsIcon from '@mui/icons-material/Analytics';
import PeopleIcon from '@mui/icons-material/People';
import ShoppingCartIcon from '@mui/icons-material/ShoppingCart';
import ShowChartIcon from '@mui/icons-material/ShowChart';
import LogoutIcon from '@mui/icons-material/Logout';

import SalesOverview from './pages/SalesOverview';
import CustomerAnalytics from './pages/CustomerAnalytics';
import ProductPerformance from './pages/ProductPerformance';
import TeamPerformance from './pages/TeamPerformance';
import Forecasting from './pages/Forecasting';

const theme = createTheme({
  palette: {
    primary: {
      main: '#1976d2',
    },
    secondary: {
      main: '#dc004e',
    },
  },
});

function App() {
  const [drawerOpen, setDrawerOpen] = useState(false);
  const [currentPage, setCurrentPage] = useState('dashboard');

  const menuItems = [
    { id: 'dashboard', label: 'Sales Overview', icon: DashboardIcon, path: '/' },
    { id: 'customers', label: 'Customers', icon: PeopleIcon, path: '/customers' },
    { id: 'products', label: 'Products', icon: ShoppingCartIcon, path: '/products' },
    { id: 'team', label: 'Team Performance', icon: AnalyticsIcon, path: '/team' },
    { id: 'forecasting', label: 'Forecasting', icon: ShowChartIcon, path: '/forecasting' },
  ];

  const handleDrawerToggle = () => {
    setDrawerOpen(!drawerOpen);
  };

  const drawer = (
    <Box sx={{ width: 250 }}>
      <Box sx={{ p: 2 }}>
        <Typography variant="h6" component="div" sx={{ fontWeight: 'bold' }}>
          Sales Analytics BI
        </Typography>
      </Box>
      <List>
        {menuItems.map((item) => (
          <ListItem 
            button 
            key={item.id}
            onClick={() => {
              setCurrentPage(item.id);
              setDrawerOpen(false);
            }}
            sx={{ 
              backgroundColor: currentPage === item.id ? '#e3f2fd' : 'transparent',
              '&:hover': { backgroundColor: '#f5f5f5' }
            }}
          >
            <ListItemIcon>
              <item.icon />
            </ListItemIcon>
            <ListItemText primary={item.label} />
          </ListItem>
        ))}
      </List>
    </Box>
  );

  return (
    <ThemeProvider theme={theme}>
      <CssBaseline />
      <Router>
        <Box sx={{ display: 'flex' }}>
          {/* Header */}
          <AppBar position="fixed" sx={{ zIndex: 1201 }}>
            <Toolbar>
              <Button 
                color="inherit" 
                onClick={handleDrawerToggle}
                sx={{ mr: 2 }}
              >
                ☰
              </Button>
              <Typography variant="h6" component="div" sx={{ flexGrow: 1 }}>
                Enterprise Sales & Analytics BI
              </Typography>
              <Button color="inherit" startIcon={<LogoutIcon />}>
                Logout
              </Button>
            </Toolbar>
          </AppBar>

          {/* Sidebar */}
          <Drawer
            anchor="left"
            open={drawerOpen}
            onClose={handleDrawerToggle}
          >
            {drawer}
          </Drawer>

          {/* Main Content */}
          <Box sx={{ 
            flexGrow: 1, 
            mt: 8,
            p: 3,
            backgroundColor: '#fafafa',
            minHeight: '100vh'
          }}>
            <Routes>
              <Route path="/" element={<SalesOverview />} />
              <Route path="/customers" element={<CustomerAnalytics />} />
              <Route path="/products" element={<ProductPerformance />} />
              <Route path="/team" element={<TeamPerformance />} />
              <Route path="/forecasting" element={<Forecasting />} />
            </Routes>
          </Box>
        </Box>
      </Router>
    </ThemeProvider>
  );
}

export default App;
