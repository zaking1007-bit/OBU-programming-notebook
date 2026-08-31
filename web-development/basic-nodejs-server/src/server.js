import http from 'node:http';

const PORT = process.env.PORT || 3000;

// Simple structured request logger; silenced during tests to keep test output clean
const log = process.env.NODE_ENV === 'test'
  ? () => {}
  : (method, pathname, status) => {
    console.log(`[${new Date().toISOString()}] ${method} ${pathname} ${status}`);
  };

// Formats the current time for a given IANA time zone, e.g. "America/New_York"
function formatTimeInZone(timeZone) {
  return new Intl.DateTimeFormat('en-US', {
    timeZone,
    dateStyle: 'full',
    timeStyle: 'long',
  }).format(new Date());
}

export function createServer() {
  return http.createServer((req, res) => {
    const { pathname } = new URL(req.url, `http://${req.headers.host}`);

    if (req.method === 'GET' && pathname === '/') {
      res.writeHead(200, { 'Content-Type': 'application/json' });
      res.end(JSON.stringify({ message: 'Hello from basic-nodejs-server!' }));
      log(req.method, pathname, 200);
      return;
    }

    if (req.method === 'GET' && pathname.startsWith('/time/')) {
      const timeZone = decodeURIComponent(pathname.slice('/time/'.length));
      try {
        const time = formatTimeInZone(timeZone);
        res.writeHead(200, { 'Content-Type': 'application/json' });
        res.end(JSON.stringify({ timeZone, time }));
        log(req.method, pathname, 200);
      } catch {
        res.writeHead(400, { 'Content-Type': 'application/json' });
        res.end(JSON.stringify({ error: `Invalid time zone: ${timeZone}` }));
        log(req.method, pathname, 400);
      }
      return;
    }

    res.writeHead(404, { 'Content-Type': 'application/json' });
    res.end(JSON.stringify({ error: 'Not found' }));
    log(req.method, pathname, 404);
  });
}

// Only auto-start when this file is executed directly (not when imported, e.g. by tests)
if (import.meta.url === `file://${process.argv[1]}`) {
  createServer().listen(PORT, () => {
    console.log(`Server listening on http://localhost:${PORT}`);
  });
}
