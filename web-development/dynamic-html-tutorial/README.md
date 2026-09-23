# Dynamic HTML Tutorial: Course Planner

Over five class periods you will make a web page "come alive" with JavaScript. Everything runs in
your browser; there is no server yet.

## Files

| File | What it is | Do you edit it? |
|---|---|---|
| `index.html` | The page structure. Elements have `id`s so JavaScript can find them. | No (read it!) |
| `style.css` | A few simple styles, including the classes `selected`, `done`, `full`, `hidden` | No |
| `data.js` | The data: `DEPARTMENTS` and `COURSES` arrays | No |
| `app.js` | Your code. Complete the numbered TODOs. | **Yes** |

## How to work

1. Open `index.html` in Chrome, Firefox, or Edge.
2. Open the developer tools: **F12** (Windows) or **Cmd+Option+I** (Mac).
3. Keep the **Console** tab open. Errors show up there in red with a file name and line number.
4. After every change to `app.js`: save, then reload the page.
5. Use the **Elements** tab to see the live DOM, including elements your code creates.

Tip: you can type JavaScript straight into the Console to experiment, for example
`document.querySelectorAll("li")` or `COURSES.length`.

---

## Day 1: Navigating the DOM

The browser turns the HTML into a tree of objects called the **DOM** (Document Object Model).
JavaScript can find any element in that tree, read it, and change it.

- [ ] **TODO 1.1**: Complete `exploreDom()` (parts a–g). Compare each result with the Elements tab.
- [ ] **TODO 1.2**: Write the recursive function `printTree()` and uncomment the call to it.
- [ ] **TODO 1.3**: Fill in the footer's "Last modified" date.

**Check yourself:** What is the difference between `children` and `childNodes`? Between
`textContent` and `innerHTML`? Try them in the Console.

## Day 2: Creating elements and populating controls

Instead of writing every `<option>` and `<tr>` in the HTML, we build them from data.

- [ ] **TODO 2.1**: `addFeature()`: a fourth feature appears in the list.
- [ ] **TODO 2.2**: `makeOption()`.
- [ ] **TODO 2.3**: `populateDepartmentSelect()`: both Department drop-downs are filled in.
- [ ] **TODO 2.4**: `addCell()`.
- [ ] **TODO 2.5**: `renderCourseTable()`: the catalog shows all 18 courses; full courses are gray.

**Check yourself:** Add a new course to `data.js` and reload. Did you have to change any HTML?

## Day 3: Events

Events let the page respond to the user: clicks, typing, key presses, form submissions.

- [ ] **TODO 3.1**: Click a feature to cross it off. Do all three steps and answer the question.
- [ ] **TODO 3.2**: The "Suggest a feature" form adds to the list without reloading the page.
- [ ] **TODO 3.3**: `showCourseDetails()`.
- [ ] **TODO 3.4**: `selectRow()`.
- [ ] **TODO 3.5**: Click a table row to highlight it and see its details.
- [ ] **TODO 3.6**: Press Escape to clear the selection.

**Check yourself:** What is the difference between `event.target` and `event.currentTarget`?
What does "bubbling" mean?

## Day 4: Filtering

- [ ] **TODO 4.1**: `applyCatalogFilters()`.
- [ ] **TODO 4.2**: The department drop-down, search box, and "Open seats only" checkbox all
      filter the table, and they work together.
- [ ] **TODO 4.3**: `populateCourseSelect()`.
- [ ] **TODO 4.4**: Quick Pick: choosing a department fills the Course drop-down with only
      that department's courses.

**Check yourself:** Why does the click-a-row feature from Day 3 still work after the table has
been rebuilt by filtering?

## Day 5: Application state

The schedule is stored in a JavaScript array, the **state**. Every change updates the array,
then redraws the page from it.

- [ ] **TODO 5.1**: `showMessage()`.
- [ ] **TODO 5.2 & 5.3**: `sharesDay()` and `findConflict()`.
- [ ] **TODO 5.4**: `addToSchedule()`: try adding a course twice, a full course, and two courses
      at the same time (CIS 1113 and MATH 1513).
- [ ] **TODO 5.5 & 5.6**: Remove and render. Add courses until you exceed 18 credits.
- [ ] **TODO 5.7 & 5.8**: Reload the page. Is your schedule still there?
- [ ] **TODO 5.9**: The Remove and Clear buttons.

**Check yourself:** Look at Application → Local Storage in the developer tools. What is stored?
If `data.js` came from a server instead, which of your functions would have to change?

## Challenges (optional)

- Sort the catalog by clicking a column header.
- Highlight rows in the catalog that are already in your schedule.
- Show the schedule as a weekly grid (days across, times down).
- Detect *overlapping* times, not just identical start times (you will need end times).
