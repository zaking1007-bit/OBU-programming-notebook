import { test, before, after } from 'node:test';
import assert from 'node:assert/strict';
import { createServer } from '../src/server.js';

let server;
let baseUrl;

before(async () => {
  server = createServer();
  await new Promise((resolve) => server.listen(0, resolve));
  const { port } = server.address();
  baseUrl = `http://localhost:${port}`;
});

after(async () => {
  await new Promise((resolve) => server.close(resolve));
});

test('GET / returns a welcome message', async () => {
  const res = await fetch(`${baseUrl}/`);
  const body = await res.json();

  assert.equal(res.status, 200);
  assert.equal(body.message, 'Hello from basic-nodejs-server!');
});

test('GET /time/:timeZone returns the current time in that zone', async () => {
  const res = await fetch(`${baseUrl}/time/${encodeURIComponent('America/New_York')}`);
  const body = await res.json();

  assert.equal(res.status, 200);
  assert.equal(body.timeZone, 'America/New_York');
  assert.ok(typeof body.time === 'string' && body.time.length > 0);
});

test('GET /time/:timeZone with an invalid zone returns 400', async () => {
  const res = await fetch(`${baseUrl}/time/Not/A/Zone`);
  const body = await res.json();

  assert.equal(res.status, 400);
  assert.match(body.error, /Invalid time zone/);
});

test('unknown routes return 404', async () => {
  const res = await fetch(`${baseUrl}/unknown`);

  assert.equal(res.status, 404);
});
