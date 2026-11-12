/**
 * Test suite for authentication routes
 *
 * These tests call the real routes in src/routes/auth.js. jest.setup.js points
 * them at a temporary data folder, so data/users.json is never touched.
 */

const request = require('supertest');
const jwt = require('jsonwebtoken');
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

      // PRD FR-RTE-NODE-03: missing fields are a 401, like bad credentials
      expect(response.status).toBe(401);
      expect(response.body.error).toBe('Missing required fields');
    });
  });

  describe('POST /api/auth/login when users.json can\'t be written', () => {
    const fs = require('fs');
    const path = require('path');
    const usersFile = () => path.join(process.env.DATA_DIR, 'users.json');

    afterEach(() => fs.chmodSync(usersFile(), 0o644));

    it('should answer 500 and issue no token', async () => {
      await request(app)
        .post('/api/auth/register')
        .send({ username: 'readonlyuser', password: 'password123', email: 'ro@example.com' });
      fs.chmodSync(usersFile(), 0o444);

      const response = await request(app)
        .post('/api/auth/login')
        .send({ username: 'readonlyuser', password: 'password123' });

      expect(response.status).toBe(500);
      expect(response.body.error).toBe('Failed to save user');
      expect(response.body.token).toBeUndefined();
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

  describe('GET /', () => {
    it('should list every auth and session route', async () => {
      // PRD FR-RTE-NODE-01: status plus a directory of the auth/session routes
      const response = await request(app).get('/');

      expect(response.status).toBe(200);
      expect(response.body.status).toBe('running');
      expect(response.body.endpoints.auth).toEqual({
        register: 'POST /api/auth/register',
        login: 'POST /api/auth/login',
        verify: 'GET /api/auth/verify/:token'
      });
      expect(response.body.endpoints.sessions).toEqual({
        get: 'GET /api/sessions/:username',
        save: 'POST /api/sessions/:username',
        update: 'PUT /api/sessions/:username',
        clear: 'DELETE /api/sessions/:username'
      });
    });
  });
});
