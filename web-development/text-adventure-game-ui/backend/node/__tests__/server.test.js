const request = require('supertest');
const app = require('../src/server');

describe('Service status route', () => {
  it('lists every authentication and session route', async () => {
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
