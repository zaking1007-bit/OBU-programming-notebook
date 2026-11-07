/**
 * Test suite for authentication routes
 *
 * These tests call the real routes in src/routes/auth.js. jest.setup.js points
 * them at a temporary data folder, so data/users.json is never touched.
 */

const request = require('supertest');
const jwt = require('jsonwebtoken');
const fs = require('fs');
const path = require('path');
const app = require('../src/server');

describe('Auth Routes', () => {
  describe('POST /api/auth/register', () => {
    it('should register a new user', async () => {
      const response = await request(app)
        .post('/api/auth/register')
        .send({
          username: 'testuser',
          password: 'password123',
          email: 'test@example.com'
        });

      expect(response.status).toBe(201);
      expect(response.body.message).toBe('User registered successfully');
      expect(response.body.user.username).toBe('testuser');
    });

    it('should not send the password back', async () => {
      const response = await request(app)
        .post('/api/auth/register')
        .send({
          username: 'nopassword',
          password: 'password123',
          email: 'nopassword@example.com'
        });

      expect(response.status).toBe(201);
      expect(response.body.user.password).toBeUndefined();
    });

    it('should return error for duplicate user', async () => {
      // Register first time
      await request(app)
        .post('/api/auth/register')
        .send({
          username: 'duplicateuser',
          password: 'password123',
          email: 'dup@test.com'
        });

      // Try to register again
      const response = await request(app)
        .post('/api/auth/register')
        .send({
          username: 'duplicateuser',
          password: 'password123',
          email: 'dup2@test.com'
        });

      expect(response.status).toBe(409);
      expect(response.body.error).toBe('User already exists');
    });

    it('should return error for missing fields', async () => {
      const response = await request(app)
        .post('/api/auth/register')
        .send({
          username: 'incompleteuser'
        });

      expect(response.status).toBe(400);
      expect(response.body.error).toBe('Missing required fields');
    });

    describe('persistence errors', () => {
      const usersFile = path.join(process.env.DATA_DIR, 'users.json');

      it('uses the in-memory user catalog without rereading users.json per request', async () => {
        const readFileSync = fs.readFileSync;
        const readSpy = jest.spyOn(fs, 'readFileSync').mockImplementation((file, ...args) => {
          if (file === usersFile) {
            throw new Error('simulated read failure');
          }
          return readFileSync.call(fs, file, ...args);
        });

        try {
          const response = await request(app)
            .post('/api/auth/register')
            .send({
              username: 'readfailureuser',
              password: 'password123',
              email: 'readfailure@example.com'
            });

          expect(response.status).toBe(201);
          expect(response.body.user.username).toBe('readfailureuser');
        } finally {
          readSpy.mockRestore();
        }
      });

      it('fails service initialization when users.json is malformed', () => {
        const readFileSync = fs.readFileSync;
        const readSpy = jest.spyOn(fs, 'readFileSync').mockImplementation((file, ...args) => {
          if (file === usersFile) {
            return '{';
          }
          return readFileSync.call(fs, file, ...args);
        });

        try {
          jest.isolateModules(() => {
            expect(() => require('../src/routes/auth')).toThrow(SyntaxError);
          });
        } finally {
          readSpy.mockRestore();
        }
      });

      it('returns 500 when a new user cannot be saved', async () => {
        const writeFileSync = fs.writeFileSync;
        const writeSpy = jest.spyOn(fs, 'writeFileSync').mockImplementation((file, ...args) => {
          if (file === usersFile) {
            throw new Error('simulated write failure');
          }
          return writeFileSync.call(fs, file, ...args);
        });

        try {
          const response = await request(app)
            .post('/api/auth/register')
            .send({
              username: 'writefailureuser',
              password: 'password123',
              email: 'writefailure@example.com'
            });

          expect(response.status).toBe(500);
          expect(response.body.error).toBe('Failed to save user');
        } finally {
          writeSpy.mockRestore();
        }

        const retry = await request(app)
          .post('/api/auth/register')
          .send({
            username: 'writefailureuser',
            password: 'password123',
            email: 'writefailure@example.com'
          });
        expect(retry.status).toBe(201);
      });
    });
  });

  describe('POST /api/auth/login', () => {
    beforeAll(async () => {
      // Register a test user
      await request(app)
        .post('/api/auth/register')
        .send({
          username: 'loginuser',
          password: 'password123',
          email: 'login@example.com'
        });
    });

    it('should login with valid credentials', async () => {
      const response = await request(app)
        .post('/api/auth/login')
        .send({
          username: 'loginuser',
          password: 'password123'
        });

      expect(response.status).toBe(200);
      expect(response.body.message).toBe('Login successful');
      expect(response.body.token).toBeDefined();
    });

    it('should return a token that names the user and expires', async () => {
      const response = await request(app)
        .post('/api/auth/login')
        .send({
          username: 'loginuser',
          password: 'password123'
        });

      const decoded = jwt.verify(response.body.token, process.env.JWT_SECRET);
      expect(decoded.username).toBe('loginuser');
      expect(decoded.exp).toBeGreaterThan(decoded.iat);
    });

    it('should return error for invalid credentials', async () => {
      const response = await request(app)
        .post('/api/auth/login')
        .send({
          username: 'loginuser',
          password: 'wrongpassword'
        });

      expect(response.status).toBe(401);
      expect(response.body.error).toBe('Invalid credentials');
    });

    it('should return error for non-existent user', async () => {
      const response = await request(app)
        .post('/api/auth/login')
        .send({
          username: 'nonexistent',
          password: 'password'
        });

      expect(response.status).toBe(401);
      expect(response.body.error).toBe('Invalid credentials');
    });

    it('should return error for missing fields', async () => {
      const response = await request(app)
        .post('/api/auth/login')
        .send({
          username: 'someuser'
        });

      expect(response.status).toBe(400);
      expect(response.body.error).toBe('Missing required fields');
    });
  });

  describe('GET /api/auth/verify/:token', () => {
    it('should accept a valid token', async () => {
      const token = jwt.sign({ username: 'verifyuser' }, process.env.JWT_SECRET, { expiresIn: '1h' });

      const response = await request(app).get(`/api/auth/verify/${token}`);

      expect(response.status).toBe(200);
      expect(response.body).toEqual({ valid: true, username: 'verifyuser' });
    });

    it('should report an expired token', async () => {
      const token = jwt.sign({ username: 'verifyuser' }, process.env.JWT_SECRET, { expiresIn: '-1s' });

      const response = await request(app).get(`/api/auth/verify/${token}`);

      expect(response.status).toBe(401);
      expect(response.body.error).toBe('Token expired');
    });

    it('should reject a token signed with a different secret', async () => {
      const token = jwt.sign({ username: 'verifyuser' }, 'not-the-secret');

      const response = await request(app).get(`/api/auth/verify/${token}`);

      expect(response.status).toBe(401);
      expect(response.body.error).toBe('Invalid token');
    });
  });
});
