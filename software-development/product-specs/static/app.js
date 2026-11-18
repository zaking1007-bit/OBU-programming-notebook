const messageElement = document.querySelector("#message");
const navButtons = document.querySelectorAll(".nav-button");
const screens = document.querySelectorAll(".screen");
const mealsTableBody = document.querySelector("#meals-table-body");
const ratingForm = document.querySelector("#rating-form");
const ratingMeal = document.querySelector("#rating-meal");
const ratingComment = document.querySelector("#rating-comment");
const detailsMeal = document.querySelector("#details-meal");
const mealDetails = document.querySelector("#meal-details");
const mealForm = document.querySelector("#meal-form");

function showMessage(text = "", type = "") {
  messageElement.textContent = text;
  messageElement.className = type ? `message ${type}` : "message";
}

async function request(path, options = {}) {
  const response = await fetch(path, options);
  const result = await response.json();
  if (!response.ok) {
    throw new Error(result.detail || "The request could not be completed.");
  }
  return result;
}

function formatRating(meal) {
  if (meal.count === 0) {
    return "No ratings yet";
  }
  return `${meal.average.toFixed(1)} ★ (${meal.count} ${meal.count === 1 ? "rating" : "ratings"})`;
}

function mealOptionLabel(meal) {
  return `${meal.name} – ${meal.station}`;
}

function fillMealSelect(select, meals) {
  select.replaceChildren();
  for (const meal of meals) {
    const option = document.createElement("option");
    option.value = meal.id;
    option.textContent = mealOptionLabel(meal);
    select.append(option);
  }
}

async function loadTodayMeals() {
  const meals = await request("/api/meals/today");
  mealsTableBody.replaceChildren();
  if (meals.length === 0) {
    showMessage("No meals on today's menu yet.", "empty");
    return meals;
  }

  showMessage();
  for (const meal of meals) {
    const row = document.createElement("tr");
    for (const value of [meal.name, meal.station, formatRating(meal)]) {
      const cell = document.createElement("td");
      cell.textContent = value;
      row.append(cell);
    }
    mealsTableBody.append(row);
  }
  return meals;
}

async function loadRateScreen() {
  const meals = await loadTodayMeals();
  ratingForm.hidden = meals.length === 0;
  if (meals.length === 0) {
    showMessage("No meals to rate yet.", "empty");
    return;
  }
  fillMealSelect(ratingMeal, meals);
}

async function loadDetailsScreen() {
  const meals = await loadTodayMeals();
  mealDetails.replaceChildren();
  detailsMeal.hidden = meals.length === 0;
  if (meals.length === 0) {
    showMessage("No meals to view yet.", "empty");
    return;
  }
  fillMealSelect(detailsMeal, meals);
  await showMealDetails(detailsMeal.value);
}

async function showMealDetails(mealId) {
  try {
    const result = await request(`/api/meals/${mealId}/ratings`);
    mealDetails.replaceChildren();

    const summary = document.createElement("p");
    summary.className = "meal-summary";
    summary.textContent = `Average: ${formatRating(result.meal)}`;
    mealDetails.append(summary);

    const comments = result.ratings.filter((rating) => rating.comment);
    if (comments.length === 0) {
      const empty = document.createElement("p");
      empty.className = "empty-inline";
      empty.textContent = "No comments yet.";
      mealDetails.append(empty);
      return;
    }

    const list = document.createElement("ul");
    list.className = "comments-list";
    for (const rating of comments) {
      const item = document.createElement("li");
      item.textContent = `${"★".repeat(rating.stars)}${"☆".repeat(5 - rating.stars)} – ${rating.comment}`;
      list.append(item);
    }
    mealDetails.append(list);
  } catch (error) {
    showMessage(error.message, "error");
  }
}

async function showScreen(screenName) {
  for (const screen of screens) {
    screen.hidden = screen.id !== `screen-${screenName}`;
  }
  for (const button of navButtons) {
    const active = button.dataset.screen === screenName;
    button.classList.toggle("active", active);
    if (active) {
      button.setAttribute("aria-current", "page");
    } else {
      button.removeAttribute("aria-current");
    }
  }

  showMessage();
  try {
    if (screenName === "today") {
      await loadTodayMeals();
    } else if (screenName === "rate") {
      await loadRateScreen();
    } else if (screenName === "details") {
      await loadDetailsScreen();
    }
  } catch (error) {
    showMessage(error.message, "error");
  }
}

for (const button of navButtons) {
  button.addEventListener("click", () => showScreen(button.dataset.screen));
}

detailsMeal.addEventListener("change", () => showMealDetails(detailsMeal.value));

ratingForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  const mealId = ratingMeal.value;
  try {
    await request(`/api/meals/${mealId}/ratings`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        stars: Number(document.querySelector("#rating-stars").value),
        comment: ratingComment.value,
      }),
    });
    ratingComment.value = "";
    showMessage("Thanks for rating!", "success");
    await loadTodayMeals();
    showMessage("Thanks for rating!", "success");
  } catch (error) {
    showMessage(error.message, "error");
  }
});

mealForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  const formData = new FormData(mealForm);
  try {
    await request("/api/meals", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        name: formData.get("name"),
        station: formData.get("station"),
      }),
    });
    mealForm.reset();
    showMessage("Meal added.", "success");
  } catch (error) {
    showMessage(error.message, "error");
  }
});

showScreen("today");
