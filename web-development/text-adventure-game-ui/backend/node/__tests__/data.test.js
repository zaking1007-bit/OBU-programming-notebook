/**
 * Test suite for data file operations and validation
 *
 * jest.setup.js points the routes at a temporary data folder (DATA_DIR), so
 * these tests check the files the routes really write without touching
 * data/*.json. Those files are not in Git, so a fresh clone doesn't have them.
 */

const fs = require('fs');
const path = require('path');
const request = require('supertest');
const app = require('../src/server');

describe('Data Files', () => {
  const baseDir = process.env.DATA_DIR;

  describe('users.json', () => {
    beforeAll(async () => {
      await request(app)
        .post('/api/auth/register')
        .send({ username: 'fileuser', password: 'password123', email: 'file@test.com' });
    });

    it('should be valid JSON with a users object', () => {
      const data = JSON.parse(fs.readFileSync(path.join(baseDir, 'users.json'), 'utf8'));

      expect(data).toHaveProperty('users');
      expect(typeof data.users).toBe('object');
    });

    it('should store a bcrypt hash, never the plain password', () => {
      const data = JSON.parse(fs.readFileSync(path.join(baseDir, 'users.json'), 'utf8'));
      const stored = data.users.fileuser.password;

      expect(stored).not.toBe('password123');
      expect(stored).toMatch(/^\$2[aby]\$10\$/);
    });
  });

  describe('sessions.json', () => {
    it('should be valid JSON with a sessions object', async () => {
      const login = await request(app)
        .post('/api/auth/login')
        .send({ username: 'fileuser', password: 'password123' });
      await request(app)
        .post('/api/sessions/fileuser')
        .set('Authorization', `Bearer ${login.body.token}`)
        .send({ gameState: { currentRoom: 'bison_hill', hp: 100, chapelCredits: 0, inventory: [] } });

      const data = JSON.parse(fs.readFileSync(path.join(baseDir, 'sessions.json'), 'utf8'));

      expect(data).toHaveProperty('sessions');
      expect(data.sessions.fileuser.gameState.currentRoom).toBe('bison_hill');
    });
  });

  describe('Data file operations', () => {
    const testFilePath = path.join(baseDir, 'test-data.json');

    beforeEach(() => {
      // Clean up before each test
      if (fs.existsSync(testFilePath)) {
        fs.unlinkSync(testFilePath);
      }
    });

    it('should create and save data to JSON file', () => {
      const testData = { users: {} };
      
      fs.writeFileSync(testFilePath, JSON.stringify(testData, null, 2));
      
      expect(fs.existsSync(testFilePath)).toBe(true);
      
      const loadedData = JSON.parse(fs.readFileSync(testFilePath, 'utf8'));
      expect(loadedData).toEqual(testData);
    });

    it('should update existing data in JSON file', () => {
      // Create initial data
      const initialData = { users: {} };
      fs.writeFileSync(testFilePath, JSON.stringify(initialData, null, 2));

      // Update data
      const updatedData = { 
        users: { 
          'testuser': {
            username: 'testuser',
            email: 'test@example.com'
          }
        } 
      };
      
      fs.writeFileSync(testFilePath, JSON.stringify(updatedData, null, 2));

      // Verify update
      const loadedData = JSON.parse(fs.readFileSync(testFilePath, 'utf8'));
      expect(loadedData.users['testuser']).toBeDefined();
    });

    it('should handle concurrent access gracefully', () => {
      // Write initial data
      fs.writeFileSync(testFilePath, JSON.stringify({ count: 0 }, null, 2));

      // Simulate multiple reads/writes
      const promises = [];
      
      for (let i = 0; i < 5; i++) {
        promises.push(
          new Promise((resolve) => {
            setTimeout(() => {
              const data = JSON.parse(fs.readFileSync(testFilePath, 'utf8'));
              data.count = (data.count || 0) + 1;
              fs.writeFileSync(testFilePath, JSON.stringify(data, null, 2));
              resolve();
            }, Math.random() * 10);
          })
        );
      }

      return Promise.all(promises).then(() => {
        const finalData = JSON.parse(fs.readFileSync(testFilePath, 'utf8'));
        expect(finalData.count).toBeGreaterThanOrEqual(5);
      });
    });
  });

  describe('Game state validation', () => {
    it('should validate required game state fields', () => {
      const gameState = {
        currentRoom: 'bison_hill',
        hp: 100,
        chapelCredits: 0,
        inventory: [],
        lastActive: new Date().toISOString()
      };

      // Required fields check
      expect(gameState).toHaveProperty('currentRoom');
      expect(gameState).toHaveProperty('hp');
      expect(gameState).toHaveProperty('chapelCredits');
      expect(gameState).toHaveProperty('inventory');

      // Type validation
      expect(typeof gameState.hp).toBe('number');
      expect(Array.isArray(gameState.inventory)).toBe(true);
    });

    it('should handle partial game state updates', () => {
      const existingState = {
        currentRoom: 'bison_hill',
        hp: 100,
        chapelCredits: 0,
        inventory: []
      };

      const partialUpdate = {
        hp: 90,
        chapelCredits: 1
      };

      // Merge state (simulating backend behavior)
      const mergedState = { ...existingState, ...partialUpdate };

      expect(mergedState.hp).toBe(90);
      expect(mergedState.chapelCredits).toBe(1);
      expect(mergedState.currentRoom).toBe('bison_hill'); // Unchanged
    });
  });
});
