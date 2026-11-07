/**
 * Authentication routes for OBU Campus Adventure game
 * Handles user registration and login with JWT tokens
 */

const express = require('express');
const jwt = require('jsonwebtoken');
const bcrypt = require('bcryptjs');
const fs = require('fs');
const path = require('path');

const router = express.Router();

// JWT Secret - use environment variable in production
const JWT_SECRET = process.env.JWT_SECRET || 'obu-campus-adventure-secret-key-2024';
const JWT_EXPIRY = process.env.JWT_EXPIRY || '24h';

// Data file path
const usersFilePath = path.join(process.env.DATA_DIR || path.join(__dirname, '../../data'), 'users.json');

/**
 * Load users from JSON file
 */
function loadUsers() {
  if (!fs.existsSync(usersFilePath)) {
    return { users: {} };
  }

  const data = JSON.parse(fs.readFileSync(usersFilePath, 'utf8'));
  if (!data || !data.users || typeof data.users !== 'object' || Array.isArray(data.users)) {
    throw new Error('users.json must contain a users object');
  }
  return data;
}

/**
 * Save the in-memory user catalog to JSON after a successful change.
 */
function saveUsers() {
  try {
    fs.writeFileSync(usersFilePath, JSON.stringify(usersData, null, 2));
    return true;
  } catch (error) {
    console.error('Error saving users:', error);
    return false;
  }
}

// Load once when the service starts; route handlers then share this catalog.
const usersData = loadUsers();

/**
 * Generate JWT token for user
 */
function generateToken(username) {
  return jwt.sign(
    { username },
    JWT_SECRET,
    { expiresIn: JWT_EXPIRY }
  );
}

/**
 * @route   POST /api/auth/register
 * @desc    Register a new user
 * @access  Public
 */
router.post('/register', (req, res) => {
  const { username, password, email } = req.body;

  // Validate input
  if (!username || !password || !email) {
    return res.status(400).json({
      error: 'Missing required fields',
      fields: { username, password, email }
    });
  }

  // Check if user already exists
  if (usersData.users[username]) {
    return res.status(409).json({
      error: 'User already exists',
      username
    });
  }

  // Hash password
  const salt = bcrypt.genSaltSync(10);
  const hashedPassword = bcrypt.hashSync(password, salt);

  // Create new user
  const newUser = {
    username,
    email,
    password: hashedPassword,
    createdAt: new Date().toISOString(),
    lastLogin: null
  };

  usersData.users[username] = newUser;

  if (saveUsers()) {
    res.status(201).json({
      message: 'User registered successfully',
      user: {
        username: newUser.username,
        email: newUser.email,
        createdAt: newUser.createdAt
      }
    });
  } else {
    delete usersData.users[username];
    res.status(500).json({ error: 'Failed to save user' });
  }
});

/**
 * @route   POST /api/auth/login
 * @desc    Login and get JWT token
 * @access  Public
 */
router.post('/login', (req, res) => {
  const { username, password } = req.body;

  // Validate input
  if (!username || !password) {
    return res.status(400).json({
      error: 'Missing required fields',
      fields: { username, password }
    });
  }

  // Check if user exists
  if (!usersData.users[username]) {
    return res.status(401).json({
      error: 'Invalid credentials'
    });
  }

  const user = usersData.users[username];

  // Verify password
  const isPasswordValid = bcrypt.compareSync(password, user.password);

  if (!isPasswordValid) {
    return res.status(401).json({
      error: 'Invalid credentials'
    });
  }

  // Update last login time
  const previousLastLogin = user.lastLogin;
  user.lastLogin = new Date().toISOString();
  if (!saveUsers()) {
    user.lastLogin = previousLastLogin;
    return res.status(500).json({ error: 'Failed to save login time' });
  }

  // Generate JWT token
  const token = generateToken(username);

  res.json({
    message: 'Login successful',
    token,
    user: {
      username: user.username,
      email: user.email,
      lastLogin: user.lastLogin
    }
  });
});

/**
 * @route   GET /api/auth/verify/:token
 * @desc    Verify JWT token validity
 * @access  Public (for testing)
 */
router.get('/verify/:token', (req, res) => {
  const { token } = req.params;

  try {
    const decoded = jwt.verify(token, JWT_SECRET);
    res.json({
      valid: true,
      username: decoded.username
    });
  } catch (error) {
    if (error.name === 'TokenExpiredError') {
      return res.status(401).json({ valid: false, error: 'Token expired' });
    }
    
    res.status(401).json({ valid: false, error: 'Invalid token' });
  }
});

module.exports = router;
