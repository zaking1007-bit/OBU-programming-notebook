/*
 * data.js — the data the page works with.
 *
 * For now the data is hard-coded here. When we add a backend, these arrays
 * will come from a server (for example, fetch("/api/courses")) and this file
 * goes away. The code in app.js only cares that DEPARTMENTS and COURSES exist.
 */

const DEPARTMENTS = [
    { code: "CIS",  name: "Computer Science" },
    { code: "MATH", name: "Mathematics" },
    { code: "PHYS", name: "Physics" },
    { code: "ENGL", name: "English" },
    { code: "HIST", name: "History" }
];

// days: M T W R F (R = Thursday).  seats: open seats remaining.
const COURSES = [
    { code: "CIS 1113",  title: "Programming I",                  dept: "CIS",  credits: 3, days: "MWF", time: "9:00 AM",  seats: 12 },
    { code: "CIS 1123",  title: "Programming II",                 dept: "CIS",  credits: 3, days: "MWF", time: "10:00 AM", seats: 8 },
    { code: "CIS 2143",  title: "Web Programming",                dept: "CIS",  credits: 3, days: "TR",  time: "9:30 AM",  seats: 0 },
    { code: "CIS 2213",  title: "Data Structures",                dept: "CIS",  credits: 3, days: "MWF", time: "11:00 AM", seats: 5 },
    { code: "CIS 3323",  title: "Database Systems",               dept: "CIS",  credits: 3, days: "TR",  time: "1:00 PM",  seats: 15 },
    { code: "MATH 1513", title: "College Algebra",                dept: "MATH", credits: 3, days: "MWF", time: "9:00 AM",  seats: 20 },
    { code: "MATH 2144", title: "Calculus I",                     dept: "MATH", credits: 4, days: "MTWR", time: "10:00 AM", seats: 3 },
    { code: "MATH 2244", title: "Calculus II",                    dept: "MATH", credits: 4, days: "MTWR", time: "11:00 AM", seats: 0 },
    { code: "MATH 2313", title: "Discrete Mathematics",           dept: "MATH", credits: 3, days: "TR",  time: "9:30 AM",  seats: 9 },
    { code: "PHYS 2014", title: "General Physics I",              dept: "PHYS", credits: 4, days: "MWF", time: "1:00 PM",  seats: 18 },
    { code: "PHYS 2024", title: "General Physics II",             dept: "PHYS", credits: 4, days: "MWF", time: "2:00 PM",  seats: 11 },
    { code: "PHYS 3113", title: "Electronics",                    dept: "PHYS", credits: 3, days: "TR",  time: "2:30 PM",  seats: 6 },
    { code: "ENGL 1113", title: "Composition I",                  dept: "ENGL", credits: 3, days: "TR",  time: "8:00 AM",  seats: 22 },
    { code: "ENGL 1213", title: "Composition II",                 dept: "ENGL", credits: 3, days: "MWF", time: "8:00 AM",  seats: 17 },
    { code: "ENGL 2543", title: "World Literature",               dept: "ENGL", credits: 3, days: "TR",  time: "1:00 PM",  seats: 0 },
    { code: "HIST 1483", title: "United States History to 1877",  dept: "HIST", credits: 3, days: "MWF", time: "11:00 AM", seats: 25 },
    { code: "HIST 1493", title: "United States History Since 1877", dept: "HIST", credits: 3, days: "TR", time: "11:00 AM", seats: 14 },
    { code: "HIST 2213", title: "Western Civilization",           dept: "HIST", credits: 3, days: "MWF", time: "2:00 PM",  seats: 4 }
];
