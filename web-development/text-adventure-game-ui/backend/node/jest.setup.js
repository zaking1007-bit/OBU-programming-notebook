/**
 * Runs before each test file. Points the routes at a fresh temporary data
 * folder and a known secret, so tests never read or write data/users.json
 * or data/sessions.json, and never depend on your .env.
 */

const fs = require('fs');
const os = require('os');
const path = require('path');

process.env.DATA_DIR = fs.mkdtempSync(path.join(os.tmpdir(), 'obu-auth-test-'));
process.env.JWT_SECRET = 'test-secret';

fs.writeFileSync(path.join(process.env.DATA_DIR, 'users.json'), JSON.stringify({ users: {} }, null, 2));
fs.writeFileSync(path.join(process.env.DATA_DIR, 'sessions.json'), JSON.stringify({ sessions: {} }, null, 2));

afterAll(() => {
  fs.rmSync(process.env.DATA_DIR, { recursive: true, force: true });
});
