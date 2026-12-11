const fs = require('fs');
const path = require('path');
const vm = require('vm');

const apiSourcePath = path.join(__dirname, '../../../ui/api.js');
const apiSource = fs.readFileSync(apiSourcePath, 'utf8');

function loadGameApi(fetch, search = '', token = null, legacyToken = null) {
  const context = {
    fetch,
    window: { location: { search } },
    URLSearchParams,
    sessionStorage: {
      getItem: (key) => {
        if (key === 'token') return token;
        if (key === 'obu-campus-token') return legacyToken;
        return null;
      }
    }
  };
  vm.runInNewContext(
    `${apiSource}\n;globalThis.__GameApiForTest = GameApi;`,
    context,
    { filename: apiSourcePath }
  );
  return context.__GameApiForTest;
}

function response({
  ok = true,
  status = 200,
  statusText = 'OK',
  body = {}
} = {}) {
  return {
    ok,
    status,
    statusText,
    json: jest.fn().mockResolvedValue(body)
  };
}

describe('UI server API adapter', () => {
  it('fetches the item catalog directly and returns its JSON response', async () => {
    const fetch = jest.fn().mockResolvedValue(response({ body: [{ itemId: 'mug_of_coffee' }] }));
    const api = loadGameApi(fetch);

    await expect(api.getItems()).resolves.toEqual([{ itemId: 'mug_of_coffee' }]);
    expect(fetch).toHaveBeenCalledWith('http://localhost:8000/api/items');
  });

  it('converts an item-catalog HTTP error into an ApiError', async () => {
    const fetch = jest.fn().mockResolvedValue(response({
      ok: false,
      status: 404,
      statusText: 'Not Found',
      body: { detail: 'Catalog unavailable' }
    }));
    const api = loadGameApi(fetch);

    await expect(api.getItems()).rejects.toMatchObject({
      status: 404,
      detail: 'Catalog unavailable',
      message: 'Catalog unavailable'
    });
  });

  it('encodes usernames in the session path and returns session data', async () => {
    const fetch = jest.fn().mockResolvedValue(response({ body: { hp: 100 } }));
    const api = loadGameApi(fetch);

    await expect(api.getSession('alice /student')).resolves.toEqual({ hp: 100 });
    expect(fetch).toHaveBeenCalledWith(
      'http://localhost:8000/api/game/session/alice%20%2Fstudent',
      { headers: {} }
    );
  });

  it('sends the stored bearer token with shared and hand-written FastAPI requests', async () => {
    const fetch = jest.fn()
      .mockResolvedValueOnce(response({ body: { roomName: 'Raley Chapel' } }))
      .mockResolvedValueOnce(response({ body: { hp: 100 } }));
    const api = loadGameApi(fetch, '', 'signed.token');

    await api.move('alice', 'raley_chapel');
    await api.getSession('alice');

    expect(fetch.mock.calls).toEqual([
      [
        'http://localhost:8000/api/map/move/alice',
        {
          method: 'POST',
          headers: {
            Authorization: 'Bearer signed.token',
            'Content-Type': 'application/json'
          },
          body: JSON.stringify({ destinationNode: 'raley_chapel' })
        }
      ],
      [
        'http://localhost:8000/api/game/session/alice',
        { headers: { Authorization: 'Bearer signed.token' } }
      ]
    ]);
  });

  it('uses the legacy saved token when no current token is stored', async () => {
    const fetch = jest.fn().mockResolvedValue(response({ body: [] }));
    const api = loadGameApi(fetch, '', null, 'legacy.token');

    await api.getLandmarks();

    expect(fetch).toHaveBeenCalledWith(
      'http://localhost:8000/api/map/landmarks',
      { method: 'GET', headers: { Authorization: 'Bearer legacy.token' } }
    );
  });

  it('saves a game state to Node with the bearer token', async () => {
    const fetch = jest.fn().mockResolvedValue(response({
      body: { message: 'Session saved successfully' }
    }));
    const api = loadGameApi(fetch, '', 'signed.token');
    const gameState = {
      currentRoom: 'raley_chapel',
      hp: 90,
      chapelCredits: 1,
      inventory: ['mug_of_coffee']
    };

    await expect(api.saveSession('alice/student', gameState))
      .resolves.toEqual({ message: 'Session saved successfully' });
    expect(fetch).toHaveBeenCalledWith(
      'https://localhost:3000/api/sessions/alice%2Fstudent',
      {
        method: 'POST',
        headers: {
          Authorization: 'Bearer signed.token',
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({ gameState })
      }
    );
  });

  it('sends move and combat requests with the expected JSON bodies', async () => {
    const fetch = jest.fn()
      .mockResolvedValueOnce(response({ body: { roomName: 'Raley Chapel' } }))
      .mockResolvedValueOnce(response({ body: { outcome: 'ongoing' } }))
      .mockResolvedValueOnce(response({ body: { outcome: 'fled' } }));
    const api = loadGameApi(fetch);

    await expect(api.move('freshman/student', 'raley_chapel'))
      .resolves.toEqual({ roomName: 'Raley Chapel' });
    await expect(api.combatTurn('freshman/student', 'use_item', 'study_guide'))
      .resolves.toEqual({ outcome: 'ongoing' });
    await expect(api.combatTurn('freshman/student', 'flee'))
      .resolves.toEqual({ outcome: 'fled' });

    expect(fetch.mock.calls).toEqual([
      [
        'http://localhost:8000/api/map/move/freshman%2Fstudent',
        {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ destinationNode: 'raley_chapel' })
        }
      ],
      [
        'http://localhost:8000/api/combat/turn/freshman%2Fstudent',
        {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ action: 'use_item', itemId: 'study_guide' })
        }
      ],
      [
        'http://localhost:8000/api/combat/turn/freshman%2Fstudent',
        {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ action: 'flee' })
        }
      ]
    ]);
  });

  it('turns an HTTP error detail into an ApiError', async () => {
    const fetch = jest.fn().mockResolvedValue(response({
      ok: false,
      status: 400,
      statusText: 'Bad Request',
      body: { detail: 'Cannot move there' }
    }));
    const api = loadGameApi(fetch);

    await expect(api.getLandmarks()).rejects.toMatchObject({
      name: 'Error',
      status: 400,
      detail: 'Cannot move there',
      message: 'Cannot move there'
    });
  });

  it('uses the HTTP status when an error response has no detail', async () => {
    const fetch = jest.fn().mockResolvedValue(response({
      ok: false,
      status: 503,
      statusText: 'Service Unavailable',
      body: {}
    }));
    const api = loadGameApi(fetch);

    await expect(api.getLandmarks()).rejects.toMatchObject({
      status: 503,
      detail: '503 Service Unavailable'
    });
  });

  it('converts network failures into a connection ApiError', async () => {
    const fetch = jest.fn().mockRejectedValue(new Error('offline'));
    const api = loadGameApi(fetch);

    await expect(api.getLandmarks()).rejects.toMatchObject({
      status: 0,
      detail: "Can't reach the server at http://localhost:8000. Is uvicorn running?"
    });
  });

  it('handles non-JSON response bodies for shared requests', async () => {
    const successFetch = jest.fn().mockResolvedValue({
      ok: true,
      status: 200,
      statusText: 'OK',
      json: jest.fn().mockRejectedValue(new SyntaxError('invalid JSON'))
    });
    const successApi = loadGameApi(successFetch);
    await expect(successApi.getLandmarks()).resolves.toEqual({});

    const errorFetch = jest.fn().mockResolvedValue({
      ok: false,
      status: 502,
      statusText: 'Bad Gateway',
      json: jest.fn().mockRejectedValue(new SyntaxError('invalid JSON'))
    });
    const errorApi = loadGameApi(errorFetch);
    await expect(errorApi.getLandmarks()).rejects.toMatchObject({
      status: 502,
      detail: '502 Bad Gateway'
    });
  });

  it('uses HTTPS when requested in the page URL', async () => {
    const fetch = jest.fn().mockResolvedValue(response({ body: [] }));
    const api = loadGameApi(fetch, '?api=https');

    await api.getItems();

    expect(fetch).toHaveBeenCalledWith('https://localhost:8000/api/items');
  });

  it('sends registration and login to the Node HTTP service and verifies stored tokens', async () => {
    const credentials = { username: 'alice', email: 'alice@example.com', password: 'secret' };
    const fetch = jest.fn()
      .mockResolvedValueOnce(response({ status: 201, body: { message: 'registered' } }))
      .mockResolvedValueOnce(response({ body: { token: 'signed.token', user: { username: 'alice' } } }))
      .mockResolvedValueOnce(response({ body: { valid: true, username: 'alice' } }));
    const api = loadGameApi(fetch);

    await expect(api.register(credentials)).resolves.toEqual({ message: 'registered' });
    await expect(api.login({ username: 'alice', password: 'secret' }))
      .resolves.toEqual({ token: 'signed.token', user: { username: 'alice' } });
    await expect(api.verifyToken('signed.token')).resolves.toEqual({ valid: true, username: 'alice' });

    expect(fetch.mock.calls).toEqual([
      [
        'https://localhost:3000/api/auth/register',
        {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(credentials)
        }
      ],
      [
        'https://localhost:3000/api/auth/login',
        {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ username: 'alice', password: 'secret' })
        }
      ],
      [
        'https://localhost:3000/api/auth/verify/signed.token',
        { method: 'GET', headers: {} }
      ]
    ]);
  });

  it('shows Node authentication errors to the UI', async () => {
    const fetch = jest.fn().mockResolvedValue(response({
      ok: false,
      status: 401,
      statusText: 'Unauthorized',
      body: { error: 'Invalid credentials' }
    }));
    const api = loadGameApi(fetch);

    await expect(api.login({ username: 'alice', password: 'wrong' })).rejects.toMatchObject({
      status: 401,
      detail: 'Invalid credentials'
    });
  });
});
