/**
 * Integration tests for the complete game flow
 *
 * jest.setup.js points the routes at a temporary data folder, so these tests
 * never touch data/*.json.
 */

const request = require('supertest');
const app = require('../src/server');
const fs = require('fs');
const path = require('path');
const jwt = require('jsonwebtoken');

describe('Complete Game Flow Integration', () => {
  const JWT_SECRET = process.env.JWT_SECRET;

  beforeAll(() => {
    // Users that the persistence tests log in as without registering. They go in
    // the temporary users.json from jest.setup.js, never in data/users.json.
    const bcrypt = require('bcryptjs');
    const usersData = { users: {} };
    for (const username of ['stateuser', 'user1', 'user2', 'user3']) {
      usersData.users[username] = {
        username,
        email: `${username}@test.com`,
        password: bcrypt.hashSync('testpass', 10)
      };
    }
    fs.writeFileSync(path.join(process.env.DATA_DIR, 'users.json'), JSON.stringify(usersData, null, 2));
  });

  describe('Full User Journey', () => {
    it('should register, login, save and retrieve game state', async () => {
      // Step 1: Register
      const registerResponse = await request(app)
        .post('/api/auth/register')
        .send({
          username: 'journeyuser',
          password: 'password123',
          email: 'journey@test.com'
        });
      
      expect(registerResponse.status).toBe(201);

      // Step 2: Login
      const loginResponse = await request(app)
        .post('/api/auth/login')
        .send({
          username: 'journeyuser',
          password: 'password123'
        });
      
      expect(loginResponse.status).toBe(200);
      expect(loginResponse.body.token).toBeDefined();

      // Step 3: Get initial session state
      const sessionResponse = await request(app)
        .get(`/api/sessions/journeyuser`)
        .set('Authorization', `Bearer ${loginResponse.body.token}`);
      
      expect(sessionResponse.status).toBe(200);
      expect(sessionResponse.body.gameState.currentRoom).toBe('bison_hill');

      // Step 4: Save game state
      const saveResponse = await request(app)
        .post(`/api/sessions/journeyuser`)
        .set('Authorization', `Bearer ${loginResponse.body.token}`)
        .send({
          gameState: {
            currentRoom: 'geiger_center',
            hp: 90,
            chapelCredits: 1,
            inventory: ['mug_of_coffee']
          }
        });
      
      expect(saveResponse.status).toBe(200);

      // Step 5: Retrieve saved state
      const retrieveResponse = await request(app)
        .get(`/api/sessions/journeyuser`)
        .set('Authorization', `Bearer ${loginResponse.body.token}`);
      
      expect(retrieveResponse.status).toBe(200);
      expect(retrieveResponse.body.gameState.currentRoom).toBe('geiger_center');
      expect(retrieveResponse.body.gameState.chapelCredits).toBe(1);

      // Step 6: Update state
      const updateResponse = await request(app)
        .put(`/api/sessions/journeyuser`)
        .set('Authorization', `Bearer ${loginResponse.body.token}`)
        .send({
          gameState: {
            hp: 85,
            chapelCredits: 2
          }
        });
      
      expect(updateResponse.status).toBe(200);
      expect(updateResponse.body.gameState.hp).toBe(85);
      expect(updateResponse.body.gameState.chapelCredits).toBe(2);

      // Step 7: Clear session
      const clearResponse = await request(app)
        .delete(`/api/sessions/journeyuser`)
        .set('Authorization', `Bearer ${loginResponse.body.token}`);
      
      expect(clearResponse.status).toBe(200);
    });
  });

  describe('Game State Persistence', () => {
    it('should maintain state across multiple save operations', async () => {
      const token = jwt.sign({ username: 'stateuser' }, JWT_SECRET);

      // Initial save
      await request(app)
        .post('/api/sessions/stateuser')
        .set('Authorization', `Bearer ${token}`)
        .send({
          gameState: {
            currentRoom: 'bison_hill',
            hp: 100,
            chapelCredits: 0,
            inventory: []
          }
        });

      // Simulate game progression
      const progression = [
        { chapelCredits: 1, inventory: ['chapel_voucher'] },
        { chapelCredits: 2, inventory: ['chapel_voucher', 'mug_of_coffee'] },
        { hp: 80, currentRoom: 'raley_chapel' }
      ];

      for (const update of progression) {
        const response = await request(app)
          .put('/api/sessions/stateuser')
          .set('Authorization', `Bearer ${token}`)
          .send({ gameState: update });

        expect(response.status).toBe(200);

        // Verify retrieval
        const retrieveResponse = await request(app)
          .get('/api/sessions/stateuser')
          .set('Authorization', `Bearer ${token}`);
        
        expect(retrieveResponse.status).toBe(200);
        expect(retrieveResponse.body.gameState).toMatchObject(update);
      }
    });
  });

  describe('Multiple Users', () => {
    it('should maintain separate sessions for multiple users', async () => {
      const users = ['user1', 'user2', 'user3'];
      
      // Create and save state for each user
      for (const username of users) {
        const token = jwt.sign({ username }, JWT_SECRET);
        
        await request(app)
          .post(`/api/sessions/${username}`)
          .set('Authorization', `Bearer ${token}`)
          .send({
            gameState: {
              currentRoom: `${username}_location`,
              hp: 100 - users.indexOf(username) * 10,
              chapelCredits: users.indexOf(username),
              inventory: [`${username}_item`]
            }
          });
      }

      // Verify each user has their own state
      for (const username of users) {
        const token = jwt.sign({ username }, JWT_SECRET);
        
        const response = await request(app)
          .get(`/api/sessions/${username}`)
          .set('Authorization', `Bearer ${token}`);
        
        expect(response.status).toBe(200);
        expect(response.body.gameState.currentRoom).toBe(`${username}_location`);
      }
    });
  });
});
