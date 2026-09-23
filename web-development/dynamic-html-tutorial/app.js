/*
 * app.js — Course Planner (STUDENT VERSION)
 *
 * The code is organized by class day. Each day builds on the one before it.
 * The data (DEPARTMENTS and COURSES) comes from data.js, which is loaded first.
 *
 *   Day 1  Navigating the DOM and printing to the console
 *   Day 2  Creating elements and populating controls
 *   Day 3  Handling events (click, submit, keydown) and event delegation
 *   Day 4  Filtering: a filtered table and dependent drop-downs
 *   Day 5  Application state: the schedule, validation, and localStorage
 *
 * Complete the TODOs in order. The numbers (TODO 1.1, 1.2, ...) match the
 * README. Save the file and reload the page after each one to test it.
 * Keep the browser's developer tools open (F12 or Cmd+Option+I) the whole time.
 */

"use strict";


// ======================================================================
// Shared helpers (provided)
// ======================================================================

/** Returns the course object with the given code, or undefined. */
function findCourse(code) {
    return COURSES.find(course => course.code === code);
}

/** Returns the department object with the given code, or undefined. */
function findDepartment(code) {
    return DEPARTMENTS.find(dept => dept.code === code);
}


// ======================================================================
// DAY 1 — Navigating the DOM
// ======================================================================

/** TODO 1.1  Select elements, move around the tree, and print what we find. */
function exploreDom() {
    console.log("===== Day 1: Exploring the DOM =====");

    // Example: the document object is the root of the tree.
    console.log("document.title:", document.title);

    // Example: select one element by its id.
    const heading = document.getElementById("page-title");
    console.log("Heading textContent:", heading.textContent);

    // TODO 1.1a  Log the heading's tagName, then log the whole element itself.

    // TODO 1.1b  Use document.querySelector(".subtitle") and log its textContent.

    // TODO 1.1c  Use document.querySelectorAll("#feature-list li") to get every
    //            feature. Log how many there are (.length), then use forEach to
    //            log each one as "Feature 1: ...", "Feature 2: ...", etc.

    // TODO 1.1d  Get the <ul id="feature-list"> and log:
    //              - its parentElement's id
    //              - how many children it has
    //              - the text of its firstElementChild and lastElementChild
    //              - the text of the firstElementChild's nextElementSibling

    // TODO 1.1e  Get the search box (id "search-input") and log its "placeholder"
    //            attribute using getAttribute(), and its type property.

    // TODO 1.1f  Build an array with one object per <section>:
    //              { id: ..., heading: <text of its h2>, childElements: ... }
    //            and print it with console.table(...).
    //            Hint: Array.from(document.querySelectorAll("section")).map(...)

    // TODO 1.1g  console.dir(heading) — how is this different from console.log?

    // TODO 1.2  After you write printTree below, uncomment these lines:
    // console.log("----- DOM tree under <main> -----");
    // printTree(document.querySelector("main"), 0);
}

/**
 * TODO 1.2  Recursively print an element and all of its descendants, indented.
 *
 * Print one line for this element, like:   <section#catalog>
 * indented by two spaces per level of depth ("  ".repeat(depth)).
 * Include ".className" for each class the element has (element.classList).
 * Then call printTree on each child in element.children with depth + 1.
 */
function printTree(element, depth) {
}

/**
 * TODO 1.3  Our first change to the page: put document.lastModified
 * into the <span id="last-modified"> in the footer (use textContent).
 */
function showLastModified() {
}


// ======================================================================
// DAY 2 — Creating elements and populating controls
// ======================================================================

/**
 * TODO 2.1  Create a new <li>, set its textContent to text, give it the
 * class "feature" (classList.add), and append it to #feature-list.
 */
function addFeature(text) {
}

/**
 * TODO 2.2  Create and RETURN an <option> element with the given value
 * and textContent.
 */
function makeOption(value, text) {
}

/**
 * TODO 2.3  Fill a <select> with one option per department.
 *   1. Remove any existing options: select.replaceChildren()
 *   2. Append a first option made from firstValue / firstText.
 *   3. Loop over DEPARTMENTS and append an option for each one.
 *      value = dept.code, text = "CIS - Computer Science"
 */
function populateDepartmentSelect(select, firstValue, firstText) {
}

/**
 * TODO 2.4  Create a <td>, set its textContent, append it to row,
 * and RETURN the <td>.
 */
function addCell(row, text) {
}

/**
 * TODO 2.5  Rebuild the course table body from an array of courses.
 *   1. Get #course-body and clear it (replaceChildren).
 *   2. If courses is empty, add one row with one cell "No courses match."
 *      (set that cell's colSpan to 7).
 *   3. For each course:
 *        - create a <tr> and set row.dataset.code = course.code
 *          (look at the Elements panel: this becomes data-code="...")
 *        - if the course has 0 seats, add the class "full" to the row
 *        - add cells for code, title, credits, days, time, and seats
 *          (show "FULL" instead of 0 seats)
 *        - create a <button> with text "Add" and class "add-btn";
 *          disable it if the course is full; put it in a 7th cell
 *        - append the row to the table body
 *   4. Set #course-count to "Showing X of Y courses".
 */
function renderCourseTable(courses) {
}


// ======================================================================
// DAY 3 — Handling events
// ======================================================================

/**
 * TODO 3.1  Clicking a feature should toggle the class "done" on it.
 *
 * Step 1: Try adding a listener to each <li>:
 *     document.querySelectorAll("#feature-list li").forEach(li => {
 *         li.addEventListener("click", () => li.classList.toggle("done"));
 *     });
 * Step 2: After you finish TODO 3.2, add a feature with the form and click it.
 *         What happens? Why?
 * Step 3: Replace Step 1 with ONE listener on the <ul> (event delegation).
 *         Log event.type, event.target.tagName, and event.currentTarget.tagName.
 *         Only toggle "done" if event.target.tagName === "LI".
 */
function setupFeatureClicks() {
}

/**
 * TODO 3.2  Handle the "submit" event of #feature-form.
 *   1. Call event.preventDefault() (what happens if you leave this out?)
 *   2. Read and trim the value of #feature-input.
 *   3. If it is empty, put an error message in #feature-error and stop.
 *   4. Otherwise clear the error, call addFeature(text), clear the input,
 *      and put the cursor back in it (input.focus()).
 */
function setupFeatureForm() {
}

/**
 * TODO 3.3  Show one course in #course-details.
 *   1. Clear #course-details.
 *   2. If course is undefined/null, set its textContent to
 *      "Click a course in the table or use Quick Pick." and stop.
 *   3. Otherwise add an <h3> "CIS 1113: Programming I" and a <p> for each of:
 *      Department (full name: use findDepartment), Credits,
 *      Meets ("MWF at 9:00 AM"), and Open seats.
 */
function showCourseDetails(course) {
}

/**
 * TODO 3.4  Highlight one table row.
 *   1. Find the row that currently has the class "selected"
 *      (querySelector("#course-body tr.selected")) and remove the class.
 *   2. If row is not null, add the class "selected" to it.
 */
function selectRow(row) {
}

/**
 * TODO 3.5  Add ONE click listener to #course-body (event delegation).
 *   1. Find the row that was clicked: event.target.closest("tr")
 *   2. If there is no row, or it has no data-code, stop.
 *   3. If the thing clicked was an Add button (class "add-btn"), call
 *      addToSchedule(row.dataset.code) and stop.  (You write it on Day 5.)
 *   4. Otherwise call selectRow(row) and
 *      showCourseDetails(findCourse(row.dataset.code)).
 * Why is one listener on <tbody> better than one listener per row here?
 */
function setupCourseTableClicks() {
}

/**
 * TODO 3.6  Listen for "keydown" on the document. When event.key is
 * "Escape", call selectRow(null) and showCourseDetails(null).
 */
function setupKeyboardShortcuts() {
}


// ======================================================================
// DAY 4 — Filtering
// ======================================================================

/**
 * TODO 4.1  Read all three catalog controls and redraw the table.
 *   - dept:     value of #department-select ("ALL" means every department)
 *   - term:     value of #search-input, trimmed and lower-cased
 *   - openOnly: .checked of #open-only
 * Use COURSES.filter(...) to keep courses that pass ALL THREE tests:
 *   - department matches (or dept is "ALL")
 *   - term is empty, or appears in the title or code (lower-case both)
 *   - openOnly is false, or the course has seats > 0
 * Then call renderCourseTable(filtered).
 */
function applyCatalogFilters() {
}

/**
 * TODO 4.2  Call applyCatalogFilters whenever any catalog control changes:
 *   - "change" on #department-select
 *   - "input"  on #search-input    (try "change" too — what is different?)
 *   - "change" on #open-only
 */
function setupCatalogFilters() {
}

/**
 * TODO 4.3  Fill #qp-course with the courses in one department.
 *   1. Clear the select.
 *   2. If deptCode is "", add one option "-- choose a department first --",
 *      disable the select, and stop.
 *   3. Otherwise add "-- choose a course --" (value ""), then one option
 *      per course in that department ("CIS 1113 Programming I"),
 *      and enable the select.
 */
function populateCourseSelect(deptCode) {
}

/**
 * TODO 4.4  Wire up the Quick Pick controls.
 *   - "change" on #qp-department: call populateCourseSelect with its value,
 *     disable #qp-add, and clear the details (showCourseDetails(null)).
 *   - "change" on #qp-course: enable #qp-add only if a course is chosen,
 *     and show that course's details.
 *   - "click" on #qp-add: call addToSchedule with the chosen course code.
 */
function setupQuickPick() {
}


// ======================================================================
// DAY 5 — Application state
// ======================================================================

// The schedule is our "state": an array of course codes.
// The page is always redrawn FROM the state; we never read it back from the page.
let schedule = [];
const STORAGE_KEY = "coursePlanner.schedule";
const MAX_CREDITS = 18;

/**
 * TODO 5.1  Put text in #message and set its className to "error"
 * or "success" depending on isError.
 */
function showMessage(text, isError) {
}

/**
 * TODO 5.2  Return true if two day strings (like "MWF" and "TR") share
 * any day. Hint: Array.from(daysA).some(...) and daysB.includes(...)
 */
function sharesDay(daysA, daysB) {
    return false;
}

/**
 * TODO 5.3  Return the scheduled course that conflicts with this one
 * (same time AND at least one shared day), or undefined.
 * Hint: schedule.map(findCourse).find(...)
 */
function findConflict(course) {
    return undefined;
}

/**
 * TODO 5.4  Validate, then add a course to the schedule.
 *   Show an error message and stop if the course:
 *     - is already in the schedule
 *     - is full
 *     - conflicts with a scheduled course ("CIS 1113 conflicts with ...")
 *   Otherwise: push the code onto schedule, saveSchedule(), renderSchedule(),
 *   and show a success message.
 */
function addToSchedule(code) {
    console.log("TODO 5.4: add", code, "to the schedule");
}

/**
 * TODO 5.5  Remove a course from the schedule (use schedule.filter),
 * then save, re-render, and show a message.
 */
function removeFromSchedule(code) {
}

/**
 * TODO 5.6  Redraw the schedule from the schedule array.
 *   1. Clear #schedule-list. If the schedule is empty, add "No courses yet."
 *   2. For each code: add an <li> like
 *        "CIS 1113 Programming I (3 cr, MWF 9:00 AM) "
 *      with a "Remove" button inside it (class "remove-btn",
 *      data-code set to the course code). Add up the credits as you go.
 *   3. Show the total in #credit-total.
 *   4. Show #credit-warning only if total > MAX_CREDITS
 *      (hint: classList.toggle("hidden", condition)).
 *   5. Disable #clear-schedule when the schedule is empty.
 */
function renderSchedule() {
}

/**
 * TODO 5.7  Save the schedule in the browser:
 *   localStorage.setItem(STORAGE_KEY, JSON.stringify(schedule))
 * Wrap it in try/catch — storage can be disabled.
 */
function saveSchedule() {
}

/**
 * TODO 5.8  Load the saved schedule:
 *   JSON.parse(localStorage.getItem(STORAGE_KEY)) — which is null if
 *   nothing was saved yet. Keep only codes that are still in COURSES.
 *   Wrap it in try/catch and fall back to an empty schedule.
 */
function loadSchedule() {
}

/**
 * TODO 5.9  Wire up the schedule controls.
 *   - ONE click listener on #schedule-list: if a "remove-btn" was clicked,
 *     call removeFromSchedule with its data-code.
 *   - "click" on #clear-schedule: if confirm("...") is true, empty the
 *     schedule, save, re-render, and show a message.
 */
function setupSchedule() {
}


// ======================================================================
// Start-up (provided)
// ======================================================================

function init() {
    // Day 1
    exploreDom();
    showLastModified();

    // Day 2
    addFeature("Save your schedule between visits");
    populateDepartmentSelect(document.getElementById("department-select"), "ALL", "All departments");
    populateDepartmentSelect(document.getElementById("qp-department"), "", "-- choose a department --");
    populateCourseSelect("");
    renderCourseTable(COURSES);

    // Day 3
    setupFeatureClicks();
    setupFeatureForm();
    setupCourseTableClicks();
    setupKeyboardShortcuts();

    // Day 4
    setupCatalogFilters();
    setupQuickPick();

    // Day 5
    loadSchedule();
    renderSchedule();
    setupSchedule();
}

// Run init() once the HTML has been parsed and the DOM is ready.
document.addEventListener("DOMContentLoaded", init);
