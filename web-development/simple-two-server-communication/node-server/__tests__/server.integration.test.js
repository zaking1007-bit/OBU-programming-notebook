// Regression/integration test: exercises the Front Counter AND the real Kitchen
// service together, over real HTTP, the same way they'd run in production.
//
// This is skipped by default because it requires the FastAPI Kitchen server to
// already be running on localhost:8000. Start it, then run:
//
//   RUN_INTEGRATION_TESTS=1 npm test
const request = require("supertest");
const app = require("../server");

const describeIfIntegration = process.env.RUN_INTEGRATION_TESTS ? describe : describe.skip;

describeIfIntegration("POST /order (integration, real kitchen)", () => {
  test("a real order round-trips through both services", async () => {
    const response = await request(app).post("/order").send({ pizza: "veggie", size: "small" });

    expect(response.status).toBe(200);
    expect(response.body.order.preparedBy).toBe("kitchen-service");
    expect(response.body.order.prepTimeMinutes).toBe(8);
  });

  test("the real kitchen rejects an unknown pizza", async () => {
    const response = await request(app).post("/order").send({ pizza: "durian-delight", size: "small" });

    expect(response.status).toBe(400);
    expect(response.body.error).toMatch(/durian-delight/);
  });
});
