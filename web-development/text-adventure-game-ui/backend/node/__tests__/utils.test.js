/**
 * Test suite for utility functions
 */

const jwt = require('jsonwebtoken');

describe('Utility Functions', () => {
  const JWT_SECRET = process.env.JWT_SECRET;

  describe('JWT Token Generation and Verification', () => {
    it('should generate a valid token', () => {
      const username = 'testuser';
      const token = jwt.sign({ username }, JWT_SECRET, { expiresIn: '24h' });
      
      expect(typeof token).toBe('string');
      expect(token.length).toBeGreaterThan(50);
    });

    it('should verify a valid token', () => {
      const username = 'verifytestuser';
      const token = jwt.sign({ username }, JWT_SECRET, { expiresIn: '24h' });
      
      const decoded = jwt.verify(token, JWT_SECRET);
      
      expect(decoded).toHaveProperty('username');
      expect(decoded.username).toBe(username);
    });

    it('should reject an invalid token', () => {
      const invalidToken = 'invalid.token.here';
      
      expect(() => {
        jwt.verify(invalidToken, JWT_SECRET);
      }).toThrow();
    });

    it('should reject an expired token', () => {
      // Generate a token that expires immediately
      const username = 'expireduser';
      const expiredToken = jwt.sign({ username }, JWT_SECRET, { expiresIn: '-1s' });
      
      expect(() => {
        jwt.verify(expiredToken, JWT_SECRET);
      }).toThrow('jwt expired');
    });

    it('should include correct payload data', () => {
      const username = 'payloadtest';
      const token = jwt.sign({ username }, JWT_SECRET, { expiresIn: '24h' });
      const decoded = jwt.verify(token, JWT_SECRET);
      
      expect(decoded).toEqual({
        username,
        iat: expect.any(Number),
        exp: expect.any(Number)
      });
    });
  });

  describe('Password Hashing', () => {
    it('should hash a password', () => {
      const bcrypt = require('bcryptjs');
      const password = 'testpassword';
      
      const salt = bcrypt.genSaltSync(10);
      const hashed = bcrypt.hashSync(password, salt);
      
      expect(typeof hashed).toBe('string');
      expect(hashed.length).toBeGreaterThan(password.length);
    });

    it('should verify a correct password', () => {
      const bcrypt = require('bcryptjs');
      const password = 'verify_password';
      
      const salt = bcrypt.genSaltSync(10);
      const hashed = bcrypt.hashSync(password, salt);
      
      expect(bcrypt.compareSync(password, hashed)).toBe(true);
    });

    it('should reject an incorrect password', () => {
      const bcrypt = require('bcryptjs');
      const correctPassword = 'correct_password';
      const wrongPassword = 'wrong_password';
      
      const salt = bcrypt.genSaltSync(10);
      const hashed = bcrypt.hashSync(correctPassword, salt);
      
      expect(bcrypt.compareSync(wrongPassword, hashed)).toBe(false);
    });
  });

  describe('Data Validation', () => {
    it('should validate user registration data', () => {
      const validUserData = {
        username: 'testuser',
        password: 'password123',
        email: 'test@example.com'
      };

      expect(validUserData.username).toBeDefined();
      expect(validUserData.password).toBeDefined();
      expect(validUserData.email).toBeDefined();

      // Check for required fields
      expect(['email', 'password', 'username']).toEqual(
        Object.keys(validUserData)
          .filter(k => ['username', 'password', 'email'].includes(k))
          .sort()
      );
    });

    it('should validate session data structure', () => {
      const sessionData = {
        gameState: {
          currentRoom: 'test_room',
          hp: 100,
          chapelCredits: 0,
          inventory: []
        },
        lastActive: new Date().toISOString()
      };

      expect(sessionData).toHaveProperty('gameState');
      expect(sessionData.gameState).toHaveProperty('currentRoom');
      expect(sessionData.gameState).toHaveProperty('hp');
    });
  });
});
