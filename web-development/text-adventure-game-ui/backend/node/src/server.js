/**
 * OBU Campus Adventure - Node.js Backend
 * Handles authentication, session management, and user data persistence
 */

const express = require('express');
const cors = require('cors');
const fs = require('fs');
const path = require('path');

// Load environment variables
require('dotenv').config();

// Fail closed: without a real JWT_SECRET, refuse to start. A fallback secret
// written in the code would let anyone who has read the code forge tokens.
if (!process.env.JWT_SECRET) {
  console.error('ERROR: JWT_SECRET is not set. Copy .env.example to .env and set JWT_SECRET to a long random string.');
  process.exit(1);
}

// Import routes
const authRoutes = require('./routes/auth');
const sessionRoutes = require('./routes/sessions');

// Initialize Express app
const app = express();
const PORT = process.env.PORT || 3000;
// Listen only on this computer by default, so nobody else on the network can
// reach the server. Set HOST=0.0.0.0 only when other machines must connect
// (for example, inside a Docker container when the project is deployed).
const HOST = process.env.HOST || '127.0.0.1';

// Middleware
app.use(cors());
app.use(express.json());

// API Routes prefix
const API_PREFIX = '/api';

// Mount routes
app.use(`${API_PREFIX}/auth`, authRoutes);
app.use(`${API_PREFIX}/sessions`, sessionRoutes);

// Root endpoint
app.get('/', (req, res) => {
  res.json({
    message: 'OBU Campus Adventure Node.js Backend',
    status: 'running',
    version: '1.0.0',
    endpoints: {
      auth: {
        register: `POST ${API_PREFIX}/auth/register`,
        login: `POST ${API_PREFIX}/auth/login`,
        verify: `GET ${API_PREFIX}/auth/verify/:token`
      },
      sessions: {
        get: `GET ${API_PREFIX}/sessions/:username`,
        save: `POST ${API_PREFIX}/sessions/:username`,
        update: `PUT ${API_PREFIX}/sessions/:username`,
        clear: `DELETE ${API_PREFIX}/sessions/:username`
      }
    }
  });
});

// Error handling middleware
app.use((err, req, res, next) => {
  console.error(err.stack);
  
  if (err.name === 'JsonWebTokenError') {
    return res.status(401).json({ error: 'Invalid token' });
  }
  
  if (err.name === 'TokenExpiredError') {
    return res.status(401).json({ error: 'Token expired' });
  }
  
  res.status(err.status || 500).json({
    error: err.message || 'Internal Server Error'
  });
});

// Start server
if (require.main === module) {
  app.listen(PORT, HOST, () => {
    console.log(`Node.js Backend running on port ${PORT}`);
    console.log(`Environment: ${process.env.NODE_ENV || 'development'}`);
    
    // Initialize users file if it doesn't exist
    const usersPath = path.join(process.env.DATA_DIR || path.join(__dirname, '../data'), 'users.json');
    if (!fs.existsSync(usersPath)) {
      fs.writeFileSync(usersPath, JSON.stringify({ users: {} }, null, 2));
      console.log('Created initial users.json file');
    }
  });
}

// Export for testing
module.exports = app;
