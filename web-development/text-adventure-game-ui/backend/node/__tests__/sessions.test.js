/**
 * Test suite for session management routes
 *
 * jest.setup.js points the routes at a temporary data folder and sets
 * JWT_SECRET, so these tests never touch data/*.json.
 */

const request = require('supertest');
const app = require('../src/server');
const fs = require('fs');
const path = require('path');
const jwt = require('jsonwebtoken');
const bcrypt = require('bcryptjs');

describe('Session Routes', () => {
  const JWT_SECRET = process.env.JWT_SECRET;
  let testToken;
  const testUsername = 'sessiontestuser';

  beforeAll(() => {
    // Create a test user in the temporary users.json the routes read
    const usersData = { users: {} };
    usersData.users[testUsername] = {
      username: testUsername,
      email: 'session@test.com',
      password: bcrypt.hashSync('testpassword', 10)
    };
    usersData.users.otheruser = {
      username: 'otheruser',
      email: 'other@test.com',
      password: bcrypt.hashSync('testpassword', 10)
    };
    fs.writeFileSync(path.join(process.env.DATA_DIR, 'users.json'), JSON.stringify(usersData, null, 2));

    // Generate a token for testing
    testToken = jwt.sign(
      { username: testUsername },
      JWT_SECRET,
      { expiresIn: '24h' }
    );
  });

  describe('GET /api/sessions/:username', () => {
    it('should get session for authenticated user', async () => {
      const response = await request(app)
        .get(`/api/sessions/${testUsername}`)
        .set('Authorization', `Bearer ${testToken}`);

      expect(response.status).toBe(200);
      expect(response.body.username).toBe(testUsername);
      expect(response.body.gameState).toBeDefined();
    });

    it('should return the default starting state when there is no save', async () => {
      // PRD FR-RTE-NODE-05: a valid token for :username gets its save or the
      // default state, even if the account isn't in users.json
      const token = jwt.sign({ username: 'nosaveuser' }, JWT_SECRET, { expiresIn: '1h' });
      const response = await request(app)
        .get('/api/sessions/nosaveuser')
        .set('Authorization', `Bearer ${token}`);

      expect(response.status).toBe(200);
      expect(response.body.username).toBe('nosaveuser');
      expect(response.body.gameState).toMatchObject({
        currentRoom: 'bison_hill',
        hp: 100,
        chapelCredits: 0,
        inventory: []
      });
    });

    it('should return 401 for unauthorized access', async () => {
      const response = await request(app)
        .get(`/api/sessions/${testUsername}`);

      expect(response.status).toBe(401);
      expect(response.body.error).toBe('Unauthorized');
    });

    it('should return 401 for invalid token', async () => {
      const response = await request(app)
        .get(`/api/sessions/${testUsername}`)
        .set('Authorization', 'Bearer invalidtoken123');

      expect(response.status).toBe(401);
    });

    it('should return 401 when the Bearer prefix is missing', async () => {
      const response = await request(app)
        .get(`/api/sessions/${testUsername}`)
        .set('Authorization', testToken);

      expect(response.status).toBe(401);
    });

    it("should return 401 for a valid token used on another user's save", async () => {
      const response = await request(app)
        .get('/api/sessions/otheruser')
        .set('Authorization', `Bearer ${testToken}`);

      expect(response.status).toBe(401);
    });

    it('should return 401 for an expired token', async () => {
      const expired = jwt.sign({ username: testUsername }, JWT_SECRET, { expiresIn: '-1s' });

      const response = await request(app)
        .get(`/api/sessions/${testUsername}`)
        .set('Authorization', `Bearer ${expired}`);

      expect(response.status).toBe(401);
    });
  });

  describe('POST /api/sessions/:username (Save)', () => {
    it('should save user session state', async () => {
      const gameState = {
        currentRoom: 'raley_chapel',
        hp: 85,
        chapelCredits: 2,
        inventory: ['chapel_voucher']
      };

      const response = await request(app)
        .post(`/api/sessions/${testUsername}`)
        .set('Authorization', `Bearer ${testToken}`)
        .send({ gameState });

      expect(response.status).toBe(200);
      expect(response.body.message).toBe('Session saved successfully');
      expect(response.body.gameState.currentRoom).toBe('raley_chapel');
    });

    it('should return error for unauthorized access', async () => {
      const response = await request(app)
        .post(`/api/sessions/${testUsername}`)
        .send({ gameState: {} });

      expect(response.status).toBe(401);
    });

    it('should return error for missing game state', async () => {
      const response = await request(app)
        .post(`/api/sessions/${testUsername}`)
        .set('Authorization', `Bearer ${testToken}`)
        .send({});

      expect(response.status).toBe(400);
      expect(response.body.error).toBe('Missing game state');
    });
  });

  describe('PUT /api/sessions/:username (Update)', () => {
    it('should update user session state', async () => {
      const partialGameState = {
        hp: 75,
        chapelCredits: 3
      };

      const response = await request(app)
        .put(`/api/sessions/${testUsername}`)
        .set('Authorization', `Bearer ${testToken}`)
        .send({ gameState: partialGameState });

      expect(response.status).toBe(200);
      expect(response.body.gameState.hp).toBe(75);
      expect(response.body.gameState.chapelCredits).toBe(3);
      // Fields not sent are kept from the earlier save
      expect(response.body.gameState.currentRoom).toBe('raley_chapel');
    });
  });

  describe('DELETE /api/sessions/:username (Clear)', () => {
    it('should clear user session', async () => {
      // First save a session
      await request(app)
        .post(`/api/sessions/${testUsername}`)
        .set('Authorization', `Bearer ${testToken}`)
        .send({
          gameState: { currentRoom: 'test_room', hp: 100 }
        });

      const response = await request(app)
        .delete(`/api/sessions/${testUsername}`)
        .set('Authorization', `Bearer ${testToken}`);

      expect(response.status).toBe(200);
      expect(response.body.message).toBe('Session cleared successfully');
    });

    it('should leave the token valid after clearing the save', async () => {
      const response = await request(app)
        .get(`/api/sessions/${testUsername}`)
        .set('Authorization', `Bearer ${testToken}`);

      expect(response.status).toBe(200);
      expect(response.body.gameState.currentRoom).toBe('bison_hill');
    });

    it('should return 404 when there is no save to clear', async () => {
      const response = await request(app)
        .delete(`/api/sessions/${testUsername}`)
        .set('Authorization', `Bearer ${testToken}`);

      expect(response.status).toBe(404);
    });
  });
});
