// Front Counter service: receives customer orders and forwards them to the Kitchen (FastAPI) service.
const express = require("express");

const app = express();
app.use(express.json());

const PORT = 3000;
const KITCHEN_URL = "http://localhost:8000";

function log(message) {
  console.log(`${new Date().toISOString()} [front-counter] ${message}`);
}

app.use((req, res, next) => {
  log(`${req.method} ${req.path}`);
  next();
});

app.get("/", (req, res) => {
  res.json({ service: "front-counter", status: "open" });
});

app.post("/order", async (req, res) => {
  const { pizza, size } = req.body;

  if (!pizza || !size) {
    log("Rejected order: missing 'pizza' or 'size'");
    return res.status(400).json({ error: "Please provide both 'pizza' and 'size'." });
  }

  log(`Forwarding order to kitchen: pizza=${pizza} size=${size}`);

  try {
    const kitchenResponse = await fetch(`${KITCHEN_URL}/prepare`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ pizza, size }),
    });

    const data = await kitchenResponse.json();

    if (!kitchenResponse.ok) {
      log(`Kitchen rejected order (status ${kitchenResponse.status}): ${data.detail}`);
      return res.status(kitchenResponse.status).json({ error: data.detail || "Kitchen rejected the order." });
    }

    log(`Kitchen accepted order: prepTimeMinutes=${data.prepTimeMinutes}`);

    res.json({
      message: `Order confirmed! Your ${data.size} ${data.pizza} pizza will be ready soon.`,
      order: data,
    });
  } catch (err) {
    log(`Failed to reach kitchen service: ${err.message}`);
    res.status(502).json({ error: "Sorry, the kitchen is closed right now (couldn't reach the kitchen service)." });
  }
});

// Only start listening when run directly (e.g. `node server.js`), not when imported by tests.
if (require.main === module) {
  app.listen(PORT, () => {
    console.log(`Front Counter server running at http://localhost:${PORT}`);
  });
}

module.exports = app;

