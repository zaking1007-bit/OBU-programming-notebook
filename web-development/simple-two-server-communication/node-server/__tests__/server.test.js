// Unit tests for the Front Counter server: the Kitchen service is mocked out,
// so these tests run fast and don't require the FastAPI server to be running.
//
// Run with: npm test
const request = require("supertest");
const app = require("../server");

describe("POST /order (unit, kitchen mocked)", () => {
  afterEach(() => {
    jest.restoreAllMocks();
  });

  test("returns 400 when pizza or size is missing", async () => {
    const response = await request(app).post("/order").send({ pizza: "cheese" });

    expect(response.status).toBe(400);
    expect(response.body.error).toMatch(/pizza.*size/i);
  });

  test("forwards a valid order to the kitchen and returns a confirmation", async () => {
    jest.spyOn(global, "fetch").mockResolvedValue({
      ok: true,
      status: 200,
      json: async () => ({
        pizza: "pepperoni",
        size: "large",
        status: "in the oven",
        prepTimeMinutes: 12,
        preparedBy: "kitchen-service",
      }),
    });

    const response = await request(app).post("/order").send({ pizza: "pepperoni", size: "large" });

    expect(global.fetch).toHaveBeenCalledWith(
      "http://localhost:8000/prepare",
      expect.objectContaining({ method: "POST" })
    );
    expect(response.status).toBe(200);
    expect(response.body.message).toBe("Order confirmed! Your large pepperoni pizza will be ready soon.");
    expect(response.body.order.prepTimeMinutes).toBe(12);
  });

  test("propagates a rejection from the kitchen", async () => {
    jest.spyOn(global, "fetch").mockResolvedValue({
      ok: false,
      status: 400,
      json: async () => ({ detail: "We don't make 'anchovy-surprise' pizza here." }),
    });

    const response = await request(app).post("/order").send({ pizza: "anchovy-surprise", size: "large" });

    expect(response.status).toBe(400);
    expect(response.body.error).toBe("We don't make 'anchovy-surprise' pizza here.");
  });

  test("returns 502 when the kitchen can't be reached", async () => {
    jest.spyOn(global, "fetch").mockRejectedValue(new Error("connect ECONNREFUSED"));

    const response = await request(app).post("/order").send({ pizza: "cheese", size: "small" });

    expect(response.status).toBe(502);
    expect(response.body.error).toMatch(/kitchen is closed/i);
  });
});
