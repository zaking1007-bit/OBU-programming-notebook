/**
 * Session management routes for OBU Campus Adventure game
 * Handles user session persistence and retrieval
 */

const express = require('express');
const jwt = require('jsonwebtoken');
const fs = require('fs');
const path = require('path');

const router = express.Router();

// JWT Secret - must match auth routes
const JWT_SECRET = process.env.JWT_SECRET || 'obu-campus-adventure-secret-key-2024';

// Data file paths
const usersFilePath = path.join(process.env.DATA_DIR || path.join(__dirname, '../../data'), 'users.json');
const sessionsFilePath = path.join(process.env.DATA_DIR || path.join(__dirname, '../../data'), 'sessions.json');

/**
 * Load users from JSON file
 */
function loadUsers() {
  try {
    if (fs.existsSync(usersFilePath)) {
      const data = fs.readFileSync(usersFilePath, 'utf8');
      return JSON.parse(data);
    }
  } catch (error) {
    console.error('Error loading users:', error);
  }
  return { users: {} };
}

/**
 * Load sessions from JSON file
 */
function loadSessions() {
  try {
    if (fs.existsSync(sessionsFilePath)) {
      const data = fs.readFileSync(sessionsFilePath, 'utf8');
      return JSON.parse(data);
    }
  } catch (error) {
    console.error('Error loading sessions:', error);
  }
  return { sessions: {} };
}

/**
 * Save sessions to JSON file
 */
function saveSessions(sessionsData) {
  try {
    fs.writeFileSync(sessionsFilePath, JSON.stringify(sessionsData, null, 2));
    return true;
  } catch (error) {
    console.error('Error saving sessions:', error);
    return false;
  }
}

/**
 * Verify JWT token from Authorization header
 */
function verifyToken(req) {
  const authHeader = req.headers.authorization;
  
  if (!authHeader || !authHeader.startsWith('Bearer ')) {
    return null;
  }

  const token = authHeader.substring(7);

  try {
    return jwt.verify(token, JWT_SECRET);
  } catch (error) {
    console.error('Token verification error:', error.message);
    return null;
  }
}

/**
 * @route   GET /api/sessions/:username
 * @desc    Get user's current session state
 * @access  Private (requires valid token)
 */
router.get('/:username', (req, res) => {
  const { username } = req.params;

  // Verify token
  const decoded = verifyToken(req);
  
  if (!decoded || decoded.username !== username) {
    return res.status(401).json({
      error: 'Unauthorized',
      message: 'Valid authentication token required'
    });
  }

  // Load user data
  const usersData = loadUsers();
  
  if (!usersData.users[username]) {
    return res.status(404).json({
      error: 'User not found',
      username
    });
  }

  // Load session data
  const sessionsData = loadSessions();
  const session = sessionsData.sessions[username];

  res.json({
    username,
    gameState: session?.gameState || {
      currentRoom: 'bison_hill',
      hp: 100,
      chapelCredits: 0,
      inventory: [],
      lastActive: new Date().toISOString()
    }
  });
});

/**
 * @route   POST /api/sessions/:username
 * @desc    Save user's session state
 * @access  Private (requires valid token)
 */
router.post('/:username', (req, res) => {
  const { username } = req.params;

  // Verify token
  const decoded = verifyToken(req);
  
  if (!decoded || decoded.username !== username) {
    return res.status(401).json({
      error: 'Unauthorized',
      message: 'Valid authentication token required'
    });
  }

  const { gameState } = req.body;

  if (!gameState) {
    return res.status(400).json({
      error: 'Missing game state',
      fields: ['currentRoom', 'hp', 'chapelCredits', 'inventory']
    });
  }

  // Load sessions
  const sessionsData = loadSessions();

  // Update session
  sessionsData.sessions[username] = {
    gameState,
    lastActive: new Date().toISOString()
  };

  if (saveSessions(sessionsData)) {
    res.json({
      message: 'Session saved successfully',
      username,
      gameState
    });
  } else {
    res.status(500).json({ error: 'Failed to save session' });
  }
});

/**
 * @route   PUT /api/sessions/:username
 * @desc    Update user's session state (partial update)
 * @access  Private (requires valid token)
 */
router.put('/:username', (req, res) => {
  const { username } = req.params;

  // Verify token
  const decoded = verifyToken(req);
  
  if (!decoded || decoded.username !== username) {
    return res.status(401).json({
      error: 'Unauthorized',
      message: 'Valid authentication token required'
    });
  }

  // Load sessions
  const sessionsData = loadSessions();
  
  let session = sessionsData.sessions[username] || {
    gameState: {},
    lastActive: new Date().toISOString()
  };

  // Merge partial updates
  if (req.body.gameState) {
    session.gameState = { ...session.gameState, ...req.body.gameState };
  }
  
  session.lastActive = new Date().toISOString();

  sessionsData.sessions[username] = session;

  if (saveSessions(sessionsData)) {
    res.json({
      message: 'Session updated successfully',
      username,
      gameState: session.gameState
    });
  } else {
    res.status(500).json({ error: 'Failed to update session' });
  }
});

/**
 * @route   DELETE /api/sessions/:username
 * @desc    Clear user's session (logout)
 * @access  Private (requires valid token)
 */
router.delete('/:username', (req, res) => {
  const { username } = req.params;

  // Verify token
  const decoded = verifyToken(req);
  
  if (!decoded || decoded.username !== username) {
    return res.status(401).json({
      error: 'Unauthorized',
      message: 'Valid authentication token required'
    });
  }

  // Load sessions
  const sessionsData = loadSessions();

  if (sessionsData.sessions[username]) {
    delete sessionsData.sessions[username];
    
    if (saveSessions(sessionsData)) {
      res.json({
        message: 'Session cleared successfully',
        username
      });
    } else {
      res.status(500).json({ error: 'Failed to clear session' });
    }
  } else {
    res.status(404).json({
      error: 'No session found',
      username
    });
  }
});

module.exports = router;
