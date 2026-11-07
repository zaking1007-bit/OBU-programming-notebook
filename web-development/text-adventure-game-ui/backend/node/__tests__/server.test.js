const request = require('supertest');
const app = require('../src/server');

describe('Service status route', () => {
  it('lists every authentication and session route', async () => {
    const response = await request(app).get('/');

    expect(response.status).toBe(200);
    expect(response.body.status).toBe('running');
    expect(response.body.endpoints.auth).toEqual({
      register: '/api/auth/register',
      login: '/api/auth/login',
      verify: '/api/auth/verify/:token'
    });
    expect(response.body.endpoints.sessions).toEqual({
      get: '/api/sessions/:username',
      save: '/api/sessions/:username'
    });
  });
});
