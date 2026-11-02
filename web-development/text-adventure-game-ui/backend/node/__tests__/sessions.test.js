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

    it('creates a session when a partial update has no prior save', async () => {
      const username = 'updatewithoutsave';
      const token = jwt.sign({ username }, JWT_SECRET);

      const response = await request(app)
        .put(`/api/sessions/${username}`)
        .set('Authorization', `Bearer ${token}`)
        .send({ gameState: { hp: 68 } });

      expect(response.status).toBe(200);
      expect(response.body.gameState).toEqual({ hp: 68 });
    });

    it.each([
      ['missing gameState', {}],
      ['empty gameState', { gameState: {} }]
    ])('accepts an update with %s as an empty update', async (_label, body) => {
      const username = `emptyupdate${body.gameState ? 'empty' : 'missing'}`;
      const token = jwt.sign({ username }, JWT_SECRET);

      const response = await request(app)
        .put(`/api/sessions/${username}`)
        .set('Authorization', `Bearer ${token}`)
        .send(body);

      expect(response.status).toBe(200);
      expect(response.body.gameState).toEqual({});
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

  describe('persistence errors', () => {
    const usersFile = path.join(process.env.DATA_DIR, 'users.json');
    const sessionsFile = path.join(process.env.DATA_DIR, 'sessions.json');

    it('returns 404 when users.json cannot be read', async () => {
      const readFileSync = fs.readFileSync;
      const readSpy = jest.spyOn(fs, 'readFileSync').mockImplementation((file, ...args) => {
        if (file === usersFile) {
          throw new Error('simulated read failure');
        }
        return readFileSync.call(fs, file, ...args);
      });

      try {
        const response = await request(app)
          .get(`/api/sessions/${testUsername}`)
          .set('Authorization', `Bearer ${testToken}`);

        expect(response.status).toBe(404);
        expect(response.body.error).toBe('User not found');
      } finally {
        readSpy.mockRestore();
      }
    });

    it('returns the starting state when sessions.json cannot be read', async () => {
      const readFileSync = fs.readFileSync;
      const readSpy = jest.spyOn(fs, 'readFileSync').mockImplementation((file, ...args) => {
        if (file === sessionsFile) {
          throw new Error('simulated read failure');
        }
        return readFileSync.call(fs, file, ...args);
      });

      try {
        const response = await request(app)
          .get(`/api/sessions/${testUsername}`)
          .set('Authorization', `Bearer ${testToken}`);

        expect(response.status).toBe(200);
        expect(response.body.gameState).toMatchObject({
          currentRoom: 'bison_hill',
          hp: 100,
          chapelCredits: 0,
          inventory: []
        });
      } finally {
        readSpy.mockRestore();
      }
    });

    it('returns the starting state when sessions.json contains malformed JSON', async () => {
      const readFileSync = fs.readFileSync;
      const readSpy = jest.spyOn(fs, 'readFileSync').mockImplementation((file, ...args) => {
        if (file === sessionsFile) {
          return '{';
        }
        return readFileSync.call(fs, file, ...args);
      });

      try {
        const response = await request(app)
          .get(`/api/sessions/${testUsername}`)
          .set('Authorization', `Bearer ${testToken}`);

        expect(response.status).toBe(200);
        expect(response.body.gameState).toMatchObject({
          currentRoom: 'bison_hill',
          hp: 100,
          chapelCredits: 0,
          inventory: []
        });
      } finally {
        readSpy.mockRestore();
      }
    });

    it('returns 500 when a session save cannot be written', async () => {
      const writeFileSync = fs.writeFileSync;
      const writeSpy = jest.spyOn(fs, 'writeFileSync').mockImplementation((file, ...args) => {
        if (file === sessionsFile) {
          throw new Error('simulated write failure');
        }
        return writeFileSync.call(fs, file, ...args);
      });

      try {
        const response = await request(app)
          .post(`/api/sessions/${testUsername}`)
          .set('Authorization', `Bearer ${testToken}`)
          .send({ gameState: { hp: 70 } });

        expect(response.status).toBe(500);
        expect(response.body.error).toBe('Failed to save session');
      } finally {
        writeSpy.mockRestore();
      }
    });
  });
});
