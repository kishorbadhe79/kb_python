const assignments = [
  { title: "Assignment 1", file: "Assignment_1.txt", description: "Python basics and language fundamentals", date: "13 December" },
  { title: "Assignment 2", file: "Assignment_2.py", questions: 10, description: "Python values, variables, and types", date: "13 December" },
  { title: "Assignment 3", file: "Assignment_3.txt", description: "User-defined functions, scope, and dynamic typing", date: "21 December" },
  { title: "Assignment 4", file: "Assignment_4.txt", description: "List, tuple, string, dictionary, and range", date: "21 December" },
  { title: "Assignment 5", file: "Assignment_5.txt", description: "bytes, bytearray, None, bool, and set", date: "21 December" },
  { title: "Assignment 6", file: "Assignment_6.txt", description: "Functions and reusable code", date: "23 December" },
  { title: "Assignment 7", file: "Assignment_7.txt", description: "Variables, scope, and Python modules", date: "23 December" },
  { title: "Assignment 8", file: "Assignment_8.txt", description: "Creating and using a user-defined module", date: "23 December" },
  { title: "Assignment 9", file: "Assignment_9.py", questions: 5, description: "Programs with functions: greater, square, cube, divisibility", date: "24 December"  },
  { title: "Assignment 10", file: "Assignment_10.py", questions: 5, description: "Loops: table, sum, factorial, even and odd numbers", date: "24 December"  },
  { title: "Assignment 11", file: "Assignment_11.py", questions: 5, description: "Number programs: prime, digits, reverse, palindrome", date: "25 December" },
  { title: "Assignment 12", file: "Assignment_12.py", questions: 5, description: "Vowel check, factors, arithmetic, number series", date: "25 December" },
  { title: "Assignment 13", file: "Assignment_13.py", questions: 5, description: "Area, perfect number, binary, and grades", date: "25 December" },
  { title: "Assignment 14", file: "Assignment_14.py", questions: 10, description: "Lambda functions", date: "29 December" },
  { title: "Assignment 15", file: "Assignment_15.py", questions: 10, description: "Lambda with map, filter, and reduce", date: "29 December" },
  { title: "Assignment 16", file: "Assignment_16.py", questions: 10, description: "Functions, conditions, loops, and strings", date: "30 December" },
  { title: "Assignment 17", file: "Assignment_17.py", questions: 10, description: "Arithmetic module, patterns, and number programs", date: "30 December" },
  { title: "Assignment 18", file: "Assignment_18.py", questions: 5, description: "Lists: sum, maximum, minimum, frequency, and primes", date: "30 December" },
];
const assignmentBaseUrl = "https://raw.githubusercontent.com/kishorbadhe79/kb_python/main/Python_Applications/Assignments";

const assignmentList = document.querySelector("#assignment-list");

if (assignmentList) {
  const search = document.querySelector("#assignment-search");
  const count = document.querySelector("#assignment-count");
  const noResults = document.querySelector("#no-results");

  function renderAssignments() {
    const query = search.value.trim().toLowerCase();
    const visibleAssignments = assignments.filter(({ title, description, date = "", hidden }) =>
      !hidden && `${title} ${description} ${date}`.toLowerCase().includes(query),
    );

    assignmentList.replaceChildren();
    for (const assignment of visibleAssignments) {
      const card = document.createElement("a");
      card.className = "assignment-card";
      card.href = `assignment.html?file=${encodeURIComponent(assignment.file)}`;

      const title = document.createElement("span");
      title.className = "card-title";
      title.textContent = assignment.title;

      const description = document.createElement("span");
      description.className = "card-description";
      description.textContent = assignment.description;

      const arrow = document.createElement("span");
      arrow.className = "card-arrow";
      arrow.setAttribute("aria-hidden", "true");
      arrow.textContent = "→";

      card.append(title, description);
      if (assignment.date) {
        const date = document.createElement("span");
        date.className = "card-date";
        date.textContent = assignment.date;
        card.append(date);
      }
      card.append(arrow);
      assignmentList.append(card);
    }

    count.textContent = `${visibleAssignments.length} ${visibleAssignments.length === 1 ? "assignment" : "assignments"}`;
    noResults.hidden = visibleAssignments.length > 0;
  }

  search.addEventListener("input", renderAssignments);
  renderAssignments();
}

const assignmentTitle = document.querySelector("#assignment-title");

if (assignmentTitle) {
  const params = new URLSearchParams(window.location.search);
  const file = params.get("file");
  const assignment = assignments.find((item) => item.file === file);
  const questionCount = assignment?.questions ?? 0;
  const requested = Number(params.get("q"));
  const question = questionCount ? (Number.isInteger(requested) && requested >= 1 && requested <= questionCount ? requested : 1) : 0;
  const questionFile = question ? assignment.file.replace(/\.py$/, `_Q${question}.py`) : file;
  const tabs = document.querySelector("#question-tabs");
  const eyebrow = document.querySelector("#assignment-eyebrow");
  const status = document.querySelector("#assignment-status");
  const content = document.querySelector("#assignment-content");
  const originalFile = document.querySelector("#original-file");

  async function loadAssignment() {
    if (!assignment) {
      assignmentTitle.textContent = "Assignment not found";
      status.textContent = "Choose an assignment from the assignments list.";
      return;
    }

    assignmentTitle.textContent = question ? `${assignment.title} · Question ${question}` : assignment.title;
    if (assignment.date) {
      eyebrow.textContent = `Assignment · ${assignment.date}`;
    }

    if (questionCount) {
      const base = `assignment.html?file=${encodeURIComponent(assignment.file)}`;
      const entries = Array.from({ length: questionCount }, (_, i) => [`Q${i + 1}`, i + 1]);
      for (const [label, number] of entries) {
        const tab = document.createElement("a");
        tab.className = "question-tab";
        tab.href = `${base}&q=${number}`;
        tab.textContent = label;
        if (number === question) {
          tab.setAttribute("aria-current", "page");
        }
        tabs.append(tab);
      }
      tabs.hidden = false;
    }

    status.textContent = "Loading assignment…";
    const remotePath = `${assignmentBaseUrl}/${encodeURIComponent(questionFile)}`;
    const localPath = new URL(`../Python_Applications/Assignments/${encodeURIComponent(questionFile)}`, location.href).href;
    const isLocal = ["localhost", "127.0.0.1", ""].includes(location.hostname);
    originalFile.href = remotePath;
    originalFile.hidden = false;

    try {
      let response = isLocal ? await fetch(localPath).catch(() => null) : null;
      if (!response?.ok) {
        response = await fetch(remotePath);
      }
      if (!response.ok) {
        throw new Error(`Could not load assignment (${response.status}).`);
      }

      content.textContent = await response.text();
      content.hidden = false;
      status.textContent = "";
      document.title = `${assignmentTitle.textContent} | Python Learning`;
    } catch (error) {
      status.textContent = `${error.message} You can still open the original file below.`;
    }
  }

  loadAssignment();
}

// The PDFs sit outside mySite/, so the published site links to them on GitHub.
const documentsPath = "ref/try1/Try%20and%20test%20it/ForReferance";
const documentsBaseUrl = `https://github.com/kishorbadhe79/kb_python/blob/main/${documentsPath}`;
if (!["localhost", "127.0.0.1", ""].includes(location.hostname)) {
  for (const link of document.querySelectorAll(`a[href^="../${documentsPath}/"]`)) {
    link.href = `${documentsBaseUrl}/${link.getAttribute("href").slice(`../${documentsPath}/`.length)}`;
  }
}
