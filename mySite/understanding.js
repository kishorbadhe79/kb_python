const STORE_KEY = "kb-python-guide-v2";

const AI_BRIDGES = {
  1: "Python is the default language of AI and ML because of its readable syntax and libraries such as NumPy, pandas, scikit-learn and TensorFlow, all installed from PyPI.",
  2: "Notebooks and training scripts run top to bottom like these programs. The __pycache__ folders inside NumPy and pandas are the same bytecode caches.",
  3: "NumPy arrays and pandas columns carry a fixed dtype, so checking type(), dtype and memory use is a daily habit. Python's automatic memory management frees you to focus on the data.",
  4: "Lists and dicts are the raw shape of JSON and dataset rows. Sets give unique values and fast membership checks, tuples hold fixed shapes such as (rows, columns).",
  5: "Real pipelines read CSV, JSON and APIs instead of input(), and everything arrives as text. Casting with int() and float() is your first data-cleaning step.",
  6: "Filtering and validation. The same logic becomes boolean masks such as df[df.age > 40] and the quality checks that keep bad rows out of a model.",
  7: "Loops teach the pattern; at scale you switch to vectorised NumPy/pandas operations. A training loop over epochs and batches is literally a for loop.",
  8: "Every pipeline step (clean, engineer features, train, evaluate) is a function that takes data in and returns data out.",
  9: "Default and keyword arguments are how model.fit(epochs=10) and scikit-learn hyperparameters work. *args and **kwargs let libraries forward options.",
  10: "map, filter and reduce are the same idea as pandas apply, boolean masks and aggregations. Lambdas appear everywhere in pandas: df['x'].apply(lambda v: v * 2).",
  11: "import numpy as np and import pandas as pd use the forms you just practised. The __main__ guard keeps training scripts importable, and your own modules become helpers shared across notebooks.",
  12: "Training on many cores is multiprocessing in practice: data loaders, parallel cross-validation and Pool().map over files. Threads suit waiting jobs such as downloading data.",
  13: "Training and data scripts run from a terminal or a scheduler, so options such as a file name, an epoch count or a learning rate arrive through sys.argv (and argparse in larger tools).",
  14: "Real data is messy: missing files, bad values and dropped connections. try/except/finally keeps a long pipeline or training job from dying on one bad record, and lets you log it.",
  15: "Pipelines are rarely run by hand. Scheduled jobs refresh datasets, retrain models and send reports, whether through the schedule module, cron or tools such as Airflow.",
  16: "Reading a traceback from the bottom up is the same skill you need for shape mismatches and type errors when training models.",
  17: "Each exercise maps to a step in a real data workflow: ingest, branch, repeat, transform, aggregate, then automate.",
};

const NEXT_STEPS = [
  ["Files, JSON & CSV", "Read and write the data you will analyse."],
  ["Logging & argparse", "Report what an automation script does and read its options."],
  ["Comprehensions & generators", "Write loops, filters and maps in one clear line."],
  ["Classes & objects", "Understand how libraries expose their APIs."],
  ["NumPy & pandas", "Replace loops with fast vectorised operations."],
  ["Plots & first model", "Visualise data, then train and evaluate."],
];

const els = {
  article: document.querySelector("#guide-article"),
  loading: document.querySelector("#guide-loading"),
  error: document.querySelector("#guide-error"),
  empty: document.querySelector("#guide-empty"),
  toc: document.querySelector("#guide-toc"),
  search: document.querySelector("#topic-search"),
  searchStatus: document.querySelector("#topic-search-status"),
  sidebar: document.querySelector("#guide-sidebar"),
  toolbar: document.querySelector("#guide-toolbar"),
  recall: document.querySelector("#recall-toggle"),
  viewFocus: document.querySelector("#view-focus"),
  viewAll: document.querySelector("#view-all"),
  continueButton: document.querySelector("#continue-button"),
  ring: document.querySelector("#progress-ring"),
  percent: document.querySelector("#progress-percent"),
  label: document.querySelector("#progress-label"),
  statTopics: document.querySelector("#stat-topics"),
  statCode: document.querySelector("#stat-code"),
  statPractice: document.querySelector("#stat-practice"),
  scrollBar: document.querySelector("#scroll-progress"),
};

let state = loadState();
let sections = [];
let activeId = null;

function loadState() {
  try {
    const saved = JSON.parse(localStorage.getItem(STORE_KEY));
    return {
      reviewed: Array.isArray(saved?.reviewed) ? saved.reviewed : [],
      practice: Array.isArray(saved?.practice) ? saved.practice : [],
      recall: Boolean(saved?.recall),
      view: saved?.view === "all" ? "all" : "focus",
      last: typeof saved?.last === "string" ? saved.last : null,
    };
  } catch {
    return { reviewed: [], practice: [], recall: false, view: "focus", last: null };
  }
}

function saveState() {
  try {
    localStorage.setItem(STORE_KEY, JSON.stringify(state));
  } catch {
    // Progress simply won't persist when storage is unavailable.
  }
}

function toggleInArray(list, value) {
  const index = list.indexOf(value);
  if (index === -1) {
    list.push(value);
  } else {
    list.splice(index, 1);
  }
}

function buildCodeBlock(source) {
  const wrapper = makeCodeBlock(source);
  const pre = wrapper.querySelector("pre");

  const reveal = () => {
    if (document.body.classList.contains("recall-mode")) {
      wrapper.dataset.revealed = "true";
    }
  };
  pre.addEventListener("click", reveal);
  pre.addEventListener("keydown", (event) => {
    if ((event.key === "Enter" || event.key === " ") && document.body.classList.contains("recall-mode") && wrapper.dataset.revealed !== "true") {
      event.preventDefault();
      reveal();
    }
  });

  return wrapper;
}

function tableCells(row) {
  return row.trim().replace(/^\|/, "").replace(/\|$/, "").split("|").map((cell) => cell.trim());
}

function buildTable(rows) {
  const table = document.createElement("table");
  const head = document.createElement("thead");
  const body = document.createElement("tbody");
  const headerRow = document.createElement("tr");

  for (const value of tableCells(rows[0])) {
    const cell = document.createElement("th");
    cell.scope = "col";
    appendInlineText(cell, value);
    headerRow.append(cell);
  }
  head.append(headerRow);

  for (const row of rows.slice(2)) {
    const tableRow = document.createElement("tr");
    for (const value of tableCells(row)) {
      const cell = document.createElement("td");
      appendInlineText(cell, value);
      tableRow.append(cell);
    }
    body.append(tableRow);
  }

  table.append(head, body);
  const wrapper = document.createElement("div");
  wrapper.className = "table-scroll";
  wrapper.append(table);
  return wrapper;
}

function createSection(rawTitle, options = {}) {
  const numberMatch = rawTitle.match(/^(\d+)\.\s+(.*)$/);
  const number = numberMatch ? Number(numberMatch[1]) : null;
  const title = numberMatch ? numberMatch[2] : rawTitle;
  const id = options.id ?? slugify(title);

  const element = document.createElement("section");
  element.className = "guide-section";
  element.id = id;

  const head = document.createElement("div");
  head.className = "section-head";
  const badge = document.createElement("span");
  badge.className = "section-number";
  badge.setAttribute("aria-hidden", "true");
  badge.textContent = number ?? options.badge ?? "•";
  const heading = document.createElement("h2");
  heading.textContent = title;
  head.append(badge, heading);

  const body = document.createElement("div");
  body.className = "section-body";
  element.append(head, body);

  const section = { id, key: number !== null ? `t${number}` : null, number, title, element, head, body, toggle: null };

  if (number !== null) {
    const toggle = document.createElement("button");
    toggle.type = "button";
    toggle.className = "review-toggle";
    toggle.addEventListener("click", () => {
      toggleInArray(state.reviewed, section.key);
      saveState();
      refreshProgress();
    });
    head.append(toggle);
    section.toggle = toggle;
  }

  sections.push(section);
  els.article.append(element);
  return section;
}

function parseGuide(markdown) {
  els.article.replaceChildren();
  sections = [];

  const lines = markdown.split(/\r?\n/);
  let current = createSection("Overview", { id: "overview", badge: "i" });
  let paragraph = [];
  let list = null;
  let listType = null;

  const flushParagraph = () => {
    if (paragraph.length === 0) {
      return;
    }
    const node = document.createElement("p");
    appendInlineText(node, paragraph.join(" "));
    current.body.append(node);
    paragraph = [];
  };
  const flushList = () => {
    list = null;
    listType = null;
  };

  for (let index = 0; index < lines.length; index += 1) {
    const line = lines[index];
    const trimmed = line.trim();

    if (trimmed.startsWith("```")) {
      flushParagraph();
      flushList();
      const indent = line.match(/^\s*/)[0].length;
      const codeLines = [];
      index += 1;
      while (index < lines.length && lines[index].trim() !== "```") {
        const codeLine = lines[index];
        codeLines.push(codeLine.slice(Math.min(indent, codeLine.match(/^\s*/)[0].length)));
        index += 1;
      }
      current.body.append(buildCodeBlock(codeLines.join("\n").replace(/\n+$/, "")));
      continue;
    }

    const heading = trimmed.match(/^(#{1,3})\s+(.+)$/);
    if (heading) {
      flushParagraph();
      flushList();
      if (heading[1].length === 2) {
        current = createSection(heading[2]);
      } else if (heading[1].length === 3) {
        const subheading = document.createElement("h3");
        subheading.textContent = heading[2];
        current.body.append(subheading);
      }
      continue;
    }

    if (trimmed.startsWith("|") && index + 1 < lines.length && /^\|[\s:|-]+\|?$/.test(lines[index + 1].trim())) {
      flushParagraph();
      flushList();
      const rows = [];
      while (index < lines.length && lines[index].trim().startsWith("|")) {
        rows.push(lines[index]);
        index += 1;
      }
      current.body.append(buildTable(rows));
      index -= 1;
      continue;
    }

    const listItem = trimmed.match(/^(-|\d+\.)\s+(.+)$/);
    if (listItem) {
      flushParagraph();
      const type = listItem[1] === "-" ? "ul" : "ol";
      if (!list || listType !== type) {
        list = document.createElement(type);
        listType = type;
        current.body.append(list);
      }
      const item = document.createElement("li");
      appendInlineText(item, listItem[2]);
      list.append(item);
      continue;
    }

    if (list && /^\s{2,}\S/.test(line) && list.lastElementChild) {
      list.lastElementChild.append(document.createTextNode(" "));
      appendInlineText(list.lastElementChild, trimmed);
      continue;
    }

    if (trimmed === "") {
      flushParagraph();
      flushList();
    } else if (!trimmed.startsWith("# ")) {
      flushList();
      paragraph.push(trimmed);
    }
  }

  flushParagraph();
  buildNextSteps();
}

function buildNextSteps() {
  const section = createSection("What's next", { id: "next-steps", badge: "→" });
  const intro = document.createElement("p");
  intro.textContent = "These notes cover the language foundations. This order leads from here into AI, ML and data work.";
  const steps = document.createElement("ol");
  steps.className = "path-steps";
  for (const [name, detail] of NEXT_STEPS) {
    const item = document.createElement("li");
    const strong = document.createElement("strong");
    strong.textContent = name;
    item.append(strong, span("", detail));
    steps.append(item);
  }
  section.body.append(intro, steps);
}

function enhanceSections() {
  for (const section of sections) {
    if (section.number !== null && AI_BRIDGES[section.number]) {
      const bridge = document.createElement("aside");
      bridge.className = "ai-bridge";
      const label = document.createElement("strong");
      label.textContent = "In AI, ML & data science";
      const text = document.createElement("p");
      text.textContent = AI_BRIDGES[section.number];
      bridge.append(label, text);
      section.body.append(bridge);
    }

    if (/practice/i.test(section.title)) {
      makePracticeList(section);
    }

    const pager = document.createElement("nav");
    pager.className = "section-pager";
    pager.setAttribute("aria-label", `${section.title} navigation`);
    const prev = document.createElement("a");
    prev.className = "prev";
    const next = document.createElement("button");
    next.type = "button";
    next.className = "button button-primary next";
    const quiz = document.createElement("a");
    quiz.className = "button quiz-link";
    quiz.hidden = true;
    if (section.number !== null) {
      quiz.href = `quiz.html?topic=${section.number}&start=1`;
    }
    pager.append(prev, quiz, next);
    section.element.append(pager);
    section.pager = { prev, quiz, next };

    next.addEventListener("click", () => {
      if (section.key && !state.reviewed.includes(section.key)) {
        state.reviewed.push(section.key);
        saveState();
      }
      if (section.nextId) {
        go(section.nextId);
      }
    });
  }
}

function makePracticeList(section) {
  const list = section.body.querySelector("ol");
  if (!list) {
    return;
  }
  list.classList.add("practice-list");

  const counter = document.createElement("span");
  counter.className = "practice-count";
  section.head.insertBefore(counter, section.toggle);
  section.practiceCounter = counter;
  section.practiceTotal = list.children.length;

  [...list.children].forEach((item, index) => {
    const key = String(index);
    const label = document.createElement("label");
    const box = document.createElement("input");
    box.type = "checkbox";
    box.checked = state.practice.includes(key);
    box.addEventListener("change", () => {
      toggleInArray(state.practice, key);
      saveState();
      refreshProgress();
    });
    const text = document.createElement("span");
    text.append(...item.childNodes);
    label.append(box, text);
    item.append(label);
  });
}

function buildToc() {
  els.toc.replaceChildren();
  for (const section of sections) {
    const item = document.createElement("li");
    const link = document.createElement("a");
    link.href = `#${section.id}`;
    const mark = document.createElement("span");
    mark.className = "toc-mark";
    mark.setAttribute("aria-hidden", "true");
    const text = document.createElement("span");
    text.textContent = section.title;
    link.append(mark, text);
    item.append(link);
    els.toc.append(item);
    section.tocItem = item;
    section.tocLink = link;
    section.tocMark = mark;
  }
}

function topics() {
  return sections.filter((section) => section.number !== null);
}

function isReviewed(section) {
  return section.key !== null && state.reviewed.includes(section.key);
}

function refreshProgress() {
  const all = topics();
  const reviewed = all.filter(isReviewed);
  const percent = all.length ? Math.round((reviewed.length / all.length) * 100) : 0;

  for (const section of sections) {
    const done = isReviewed(section);
    section.element.dataset.reviewed = String(done);
    section.tocItem.dataset.reviewed = String(done);
    section.tocMark.textContent = done ? "✓" : section.number ?? section.element.querySelector(".section-number").textContent;
    section.tocLink.setAttribute("aria-label", `${section.title}${done ? " (reviewed)" : ""}`);

    if (section.toggle) {
      section.toggle.setAttribute("aria-pressed", String(done));
      section.toggle.textContent = done ? "Reviewed" : "Mark reviewed";
    }
    if (section.practiceCounter) {
      const finished = state.practice.filter((key) => Number(key) < section.practiceTotal).length;
      section.practiceCounter.textContent = `${finished}/${section.practiceTotal}`;
    }
  }

  els.ring.style.setProperty("--value", percent);
  els.ring.setAttribute("aria-label", `${percent}% reviewed`);
  els.percent.textContent = `${percent}%`;
  els.label.textContent = reviewed.length === 0 ? "Not started" : `${reviewed.length} of ${all.length} topics reviewed`;

  const next = all.find((section) => !isReviewed(section));
  if (!next) {
    els.continueButton.textContent = "All reviewed · what's next";
    els.continueButton.href = "#next-steps";
  } else {
    els.continueButton.textContent = `${reviewed.length === 0 ? "Start" : "Continue"}: ${next.title}`;
    els.continueButton.href = `#${next.id}`;
  }

  applyView();
}

async function addQuizLinks() {
  try {
    const { questions } = parseQuiz(await fetchText("Quiz"));
    for (const section of sections) {
      const count = questions.filter((question) => question.topicNumber === section.number).length;
      if (section.number !== null && count > 0) {
        section.pager.quiz.hidden = false;
        section.pager.quiz.textContent = `Quiz this topic · ${count}`;
      }
    }
  } catch {
    // The guide works without the quiz bank; links just stay hidden.
  }
}

function refreshStats() {
  const practice = sections.reduce((total, section) => total + (section.practiceTotal ?? 0), 0);
  els.statTopics.textContent = `${topics().length} topics`;
  els.statCode.textContent = `${els.article.querySelectorAll(".code-block").length} examples`;
  els.statPractice.textContent = `${practice} exercises`;
}

function searchQuery() {
  return els.search.value.trim().toLowerCase();
}

function applyView() {
  const query = searchQuery();
  const matches = query ? sections.filter((section) => section.element.textContent.toLowerCase().includes(query)) : null;
  const focus = !query && state.view === "focus";
  const order = matches ?? sections;

  for (const section of sections) {
    const matched = !matches || matches.includes(section);
    section.element.hidden = !matched || (focus && section.id !== activeId);
    section.tocItem.hidden = !matched;
  }

  els.empty.hidden = !matches || matches.length > 0;
  els.searchStatus.textContent = query ? `${matches.length} of ${sections.length} topics match` : "";
  els.viewFocus.setAttribute("aria-pressed", String(state.view === "focus"));
  els.viewAll.setAttribute("aria-pressed", String(state.view === "all"));

  order.forEach((section, index) => {
    const before = order[index - 1];
    const after = order[index + 1];
    const { prev, next } = section.pager;
    section.nextId = after?.id ?? null;

    prev.hidden = !before;
    if (before) {
      prev.href = `#${before.id}`;
      prev.textContent = `← ${before.title}`;
    }

    next.hidden = !after;
    if (after) {
      const needsMark = section.key && !isReviewed(section);
      next.textContent = needsMark ? "Mark reviewed & continue →" : `Next: ${after.title} →`;
    }
  });

  updateToc();
}

function updateToc() {
  for (const section of sections) {
    section.tocLink.setAttribute("aria-current", String(section.id === activeId));
  }
}

function go(id, { push = true, scroll = true } = {}) {
  const target = sections.find((section) => section.id === id);
  if (!target) {
    return;
  }

  els.search.value = "";
  activeId = id;
  state.last = id;
  saveState();
  refreshProgress();

  if (push && location.hash !== `#${id}`) {
    history.pushState(null, "", `#${id}`);
  }
  if (window.matchMedia("(max-width: 860px)").matches) {
    els.sidebar.open = false;
  }
  if (scroll) {
    (state.view === "focus" ? els.toolbar : target.element).scrollIntoView({ block: "start" });
  }
}

function setView(view) {
  state.view = view;
  saveState();
  applyView();
  const target = sections.find((section) => section.id === activeId);
  (view === "all" ? target?.element : els.toolbar)?.scrollIntoView({ block: "start" });
}

function setRecallMode(on) {
  document.body.classList.toggle("recall-mode", on);
  els.recall.setAttribute("aria-pressed", String(on));
  els.recall.textContent = on ? "Recall mode: on" : "Recall mode";
  for (const block of els.article.querySelectorAll(".code-block")) {
    delete block.dataset.revealed;
  }
  state.recall = on;
  saveState();
}

function watchActiveSection() {
  const visibleIds = new Set();
  const observer = new IntersectionObserver(
    (entries) => {
      for (const entry of entries) {
        if (entry.isIntersecting) {
          visibleIds.add(entry.target.id);
        } else {
          visibleIds.delete(entry.target.id);
        }
      }
      if (state.view !== "all" || searchQuery()) {
        return;
      }
      const active = sections.find((section) => visibleIds.has(section.id));
      if (active) {
        activeId = active.id;
        updateToc();
      }
    },
    { rootMargin: "-70px 0px -55% 0px" },
  );
  sections.forEach((section) => observer.observe(section.element));
}

function showError(error) {
  els.loading.hidden = true;
  els.error.hidden = false;
  els.error.replaceChildren();
  const title = document.createElement("strong");
  title.textContent = "The revision guide could not be loaded.";
  const detail = document.createElement("p");
  detail.textContent = `${error.message}. If you have just edited the notes, push them to the main branch so the published page can read them.`;
  const retry = document.createElement("button");
  retry.type = "button";
  retry.className = "button";
  retry.textContent = "Try again";
  retry.addEventListener("click", loadGuide);
  els.error.append(title, detail, retry);
}

function hashId() {
  return decodeURIComponent(location.hash.slice(1));
}

async function loadGuide() {
  els.error.hidden = true;
  els.loading.hidden = false;

  let markdown;
  try {
    markdown = await fetchText("Understanding");
  } catch (error) {
    showError(error);
    return;
  }

  parseGuide(markdown);
  enhanceSections();
  buildToc();
  refreshStats();

  const known = (id) => sections.some((section) => section.id === id);
  activeId = [hashId(), state.last].find(known) ?? sections[0].id;

  refreshProgress();
  addQuizLinks();
  watchActiveSection();
  setRecallMode(state.recall);

  els.loading.hidden = true;
  els.article.hidden = false;

  if (known(hashId()) && state.view === "all") {
    document.getElementById(hashId()).scrollIntoView();
  }
}

function initPageBehaviour() {
  const desktop = window.matchMedia("(min-width: 861px)");
  const syncSidebar = () => {
    els.sidebar.open = desktop.matches;
  };
  syncSidebar();
  desktop.addEventListener("change", syncSidebar);

  els.search.addEventListener("input", () => sections.length && applyView());
  els.search.addEventListener("keydown", (event) => {
    if (event.key === "Escape") {
      els.search.value = "";
      applyView();
    }
  });
  document.querySelector("#clear-search").addEventListener("click", () => {
    els.search.value = "";
    applyView();
    els.search.focus();
  });

  els.viewFocus.addEventListener("click", () => setView("focus"));
  els.viewAll.addEventListener("click", () => setView("all"));
  els.recall.addEventListener("click", () => setRecallMode(!state.recall));

  document.addEventListener("click", (event) => {
    const link = event.target.closest('a[href^="#"]');
    if (!link || event.metaKey || event.ctrlKey || event.shiftKey) {
      return;
    }
    const id = decodeURIComponent(link.getAttribute("href").slice(1));
    if (sections.some((section) => section.id === id)) {
      event.preventDefault();
      go(id);
    }
  });

  const syncFromHash = () => {
    if (sections.some((section) => section.id === hashId())) {
      go(hashId(), { push: false });
    }
  };
  window.addEventListener("popstate", syncFromHash);
  window.addEventListener("hashchange", syncFromHash);

  document.addEventListener("keydown", (event) => {
    const tag = document.activeElement?.tagName ?? "";
    const typing = /^(INPUT|TEXTAREA|SELECT)$/.test(tag);
    if (typing || event.metaKey || event.ctrlKey || event.altKey) {
      return;
    }
    if (event.key === "/") {
      event.preventDefault();
      els.sidebar.open = true;
      els.search.focus();
    } else if ((event.key === "ArrowRight" || event.key === "ArrowLeft") && tag !== "PRE" && sections.length && !searchQuery()) {
      const index = sections.findIndex((section) => section.id === activeId);
      const target = sections[index + (event.key === "ArrowRight" ? 1 : -1)];
      if (target) {
        go(target.id);
      }
    }
  });

  document.querySelector("#reset-progress").addEventListener("click", () => {
    if (!window.confirm("Reset reviewed topics and practice checklist on this device?")) {
      return;
    }
    state.reviewed = [];
    state.practice = [];
    saveState();
    for (const box of els.article.querySelectorAll(".practice-list input")) {
      box.checked = false;
    }
    refreshProgress();
  });

  let ticking = false;
  const onScroll = () => {
    if (ticking) {
      return;
    }
    ticking = true;
    requestAnimationFrame(() => {
      const max = document.documentElement.scrollHeight - window.innerHeight;
      els.scrollBar.style.transform = `scaleX(${max > 0 ? Math.min(window.scrollY / max, 1) : 0})`;
      ticking = false;
    });
  };
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();
}

initPageBehaviour();
loadGuide();
