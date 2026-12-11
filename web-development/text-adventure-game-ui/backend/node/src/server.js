/**
 * OBU Campus Adventure - Node.js Backend
 * Handles authentication, session management, and user data persistence
 */

const express = require('express');
const cors = require('cors');
const https = require('https');
const fs = require('fs');
const path = require('path');

// Load environment variables
require('dotenv').config();

// Import routes
const authRoutes = require('./routes/auth');
const sessionRoutes = require('./routes/sessions');

// Initialize Express app
const app = express();
const PORT = process.env.PORT || 3000;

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
  const dataDirectory = path.resolve(process.env.DATA_DIR || path.join(__dirname, '../data'));
  const usersPath = path.join(dataDirectory, 'users.json');
  const keyPath = process.env.TLS_KEY_PATH
    ? path.resolve(process.env.TLS_KEY_PATH)
    : path.join(__dirname, '../../fastapi/certs/localhost-key.pem');
  const certificatePath = process.env.TLS_CERT_PATH
    ? path.resolve(process.env.TLS_CERT_PATH)
    : path.join(__dirname, '../../fastapi/certs/localhost.pem');

  fs.mkdirSync(dataDirectory, { recursive: true });
  if (!fs.existsSync(usersPath)) {
    fs.writeFileSync(usersPath, JSON.stringify({ users: {} }, null, 2));
    console.log('Created initial users.json file');
  }

  // Local HTTPS is required so credentials and JWTs are not sent over HTTP.
  const tlsOptions = {
    key: fs.readFileSync(keyPath),
    cert: fs.readFileSync(certificatePath)
  };
  https.createServer(tlsOptions, app).listen(PORT, () => {
    console.log(`Node.js Backend running on port ${PORT}`);
    console.log(`HTTPS certificate: ${certificatePath}`);
    console.log(`Environment: ${process.env.NODE_ENV || 'development'}`);

    // Warn loudly when tokens are signed with the publicly known fallback secret
    if (!process.env.JWT_SECRET) {
      console.warn('WARNING: JWT_SECRET is not set. Tokens are signed with the fallback secret in the source code,');
      console.warn('         so anyone who has read the code can forge a token for any user. Set JWT_SECRET in .env.');
    }
  });
}

// Export for testing
module.exports = app;
