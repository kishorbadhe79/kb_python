const STORE_KEY = "kb-python-quiz-v2";

const $ = (selector) => document.querySelector(selector);
const els = {
  loading: $("#quiz-loading"),
  error: $("#quiz-error"),
  setup: $("#quiz-setup"),
  run: $("#quiz-run"),
  result: $("#quiz-result"),
  summary: $("#quiz-summary"),
  topics: $("#quiz-topics"),
  overallFill: $("#overall-fill"),
  overallText: $("#overall-text"),
  modeGroup: $("#mode-group"),
  countGroup: $("#count-group"),
  start: $("#start-quiz"),
  startMissed: $("#start-missed"),
  selection: $("#selection-summary"),
  warnings: $("#quiz-warnings"),
  warningsSummary: $("#warnings-summary"),
  warningsList: $("#warnings-list"),
  runMode: $("#run-mode"),
  runCount: $("#run-count"),
  qNavSummary: $("#q-nav-summary"),
  qNav: $("#q-nav"),
  qBack: $("#q-back"),
  runFill: $("#run-fill"),
  runProgress: $("#run-progress"),
  qTopic: $("#q-topic"),
  qText: $("#q-text"),
  qCode: $("#q-code"),
  qOptions: $("#q-options"),
  qFeedback: $("#q-feedback"),
  qHint: $("#q-hint"),
  qNext: $("#q-next"),
};

let bank = { questions: [], warnings: [] };
let topicList = [];
let store = loadStore();
let session = null;

function loadStore() {
  const fallback = { stats: {}, best: {}, prefs: { mode: "practice", count: 10, topics: null } };
  try {
    const saved = JSON.parse(localStorage.getItem(STORE_KEY));
    return {
      stats: saved?.stats && typeof saved.stats === "object" ? saved.stats : {},
      best: saved?.best && typeof saved.best === "object" ? saved.best : {},
      prefs: {
        mode: saved?.prefs?.mode === "test" ? "test" : "practice",
        count: [0, 5, 10, 20].includes(saved?.prefs?.count) ? saved.prefs.count : 10,
        topics: Array.isArray(saved?.prefs?.topics) ? saved.prefs.topics : null,
      },
    };
  } catch {
    return fallback;
  }
}

function saveStore() {
  try {
    localStorage.setItem(STORE_KEY, JSON.stringify(store));
  } catch {
    // Quiz history simply won't persist when storage is unavailable.
  }
}

function topicKey(question) {
  return String(question.topicNumber ?? question.topicSlug);
}

function shuffle(list) {
  const copy = [...list];
  for (let index = copy.length - 1; index > 0; index -= 1) {
    const swap = Math.floor(Math.random() * (index + 1));
    [copy[index], copy[swap]] = [copy[swap], copy[index]];
  }
  return copy;
}

function plural(count, word) {
  return `${count} ${word}${count === 1 ? "" : "s"}`;
}

function show(screen) {
  for (const name of ["loading", "setup", "run", "result"]) {
    els[name].hidden = name !== screen;
  }
  window.scrollTo(0, 0);
}

function buildTopics() {
  const map = new Map();
  for (const question of bank.questions) {
    const key = topicKey(question);
    if (!map.has(key)) {
      map.set(key, { key, number: question.topicNumber, title: question.topicTitle, slug: question.topicSlug, questions: [] });
    }
    map.get(key).questions.push(question);
  }
  topicList = [...map.values()].sort((a, b) => (a.number ?? 999) - (b.number ?? 999));
}

function selectedKeys() {
  return [...els.topics.querySelectorAll("input:checked")].map((input) => input.value);
}

function selectedQuestions() {
  const keys = new Set(selectedKeys());
  return bank.questions.filter((question) => keys.has(topicKey(question)));
}

function missedQuestions(pool) {
  return pool.filter((question) => store.stats[question.id]?.last === false);
}

function renderSetup() {
  const keys = store.prefs.topics ?? topicList.map((topic) => topic.key);
  els.topics.replaceChildren();

  for (const topic of topicList) {
    const known = topic.questions.filter((question) => store.stats[question.id]?.last === true).length;
    const best = store.best[topic.key];

    const item = document.createElement("li");
    const label = document.createElement("label");
    const box = document.createElement("input");
    box.type = "checkbox";
    box.value = topic.key;
    box.checked = keys.includes(topic.key);
    box.addEventListener("change", updateSelection);

    const num = document.createElement("span");
    num.className = "pick-num";
    num.textContent = topic.number ?? "•";
    const title = document.createElement("span");
    title.className = "pick-title";
    title.textContent = topic.title;
    title.title = topic.title;
    const meta = document.createElement("span");
    meta.className = "pick-meta";
    meta.textContent = `${known}/${topic.questions.length} known${best !== undefined ? ` · best ${best}%` : ""}`;

    const bar = document.createElement("span");
    bar.className = "pick-bar";
    const barFill = document.createElement("span");
    barFill.style.width = `${topic.questions.length ? Math.round((known / topic.questions.length) * 100) : 0}%`;
    bar.append(barFill);

    label.append(box, num, title, meta, bar);
    item.append(label);
    els.topics.append(item);
  }

  for (const button of els.modeGroup.querySelectorAll("button")) {
    button.setAttribute("aria-checked", String(button.dataset.mode === store.prefs.mode));
  }
  for (const button of els.countGroup.querySelectorAll("button")) {
    button.setAttribute("aria-pressed", String(Number(button.dataset.count) === store.prefs.count));
  }

  els.summary.textContent = `${plural(bank.questions.length, "question")} across ${plural(topicList.length, "topic")}. Pick what you want to revise.`;
  const knownTotal = bank.questions.filter((question) => store.stats[question.id]?.last === true).length;
  const knownPercent = bank.questions.length ? Math.round((knownTotal / bank.questions.length) * 100) : 0;
  els.overallFill.style.width = `${knownPercent}%`;
  els.overallText.textContent = `${knownTotal} of ${bank.questions.length} known (${knownPercent}%)`;

  els.warnings.hidden = bank.warnings.length === 0;
  els.warningsSummary.textContent = `${plural(bank.warnings.length, "question")} in the quiz file could not be read`;
  els.warningsList.replaceChildren(
    ...bank.warnings.map((message) => {
      const li = document.createElement("li");
      li.textContent = message;
      return li;
    }),
  );

  updateSelection();
}

function updateSelection() {
  const pool = selectedQuestions();
  const missed = missedQuestions(pool);
  const count = store.prefs.count === 0 ? pool.length : Math.min(store.prefs.count, pool.length);

  store.prefs.topics = selectedKeys();
  saveStore();

  els.start.disabled = pool.length === 0;
  els.start.textContent = pool.length ? `Start ${store.prefs.mode === "test" ? "test" : "practice"} · ${plural(count, "question")}` : "Start quiz";
  els.startMissed.disabled = missed.length === 0;
  els.startMissed.textContent = `Review missed · ${missed.length}`;
  els.selection.textContent = pool.length
    ? `${plural(pool.length, "question")} in ${plural(selectedKeys().length, "topic")}`
    : "Select at least one topic";
}

function startSession(pool, { all = false } = {}) {
  const size = all || store.prefs.count === 0 ? pool.length : Math.min(store.prefs.count, pool.length);
  session = {
    mode: store.prefs.mode,
    index: 0,
    reached: 0,
    items: shuffle(pool)
      .slice(0, size)
      .map((question) => ({ question, options: shuffle(question.options), answer: null, locked: false })),
  };
  show("run");
  renderQuestion();
}

function record(question, correct) {
  const entry = store.stats[question.id] ?? { seen: 0, correct: 0, last: null };
  entry.seen += 1;
  entry.correct += correct ? 1 : 0;
  entry.last = correct;
  store.stats[question.id] = entry;
}

function reviseLink(question, text) {
  const link = document.createElement("a");
  link.href = `understanding.html#${question.topicSlug}`;
  link.textContent = text;
  return link;
}

function answeredCount() {
  return session.items.filter((item) => item.answer !== null).length;
}

function canVisit(position) {
  return session.mode === "test" || position <= session.reached;
}

function goTo(position) {
  if (position < 0 || position >= session.items.length || !canVisit(position)) {
    return;
  }
  session.index = position;
  session.reached = Math.max(session.reached, position);
  renderQuestion();
}

function renderNav() {
  els.qNav.replaceChildren();
  els.qNavSummary.textContent = `${answeredCount()} of ${session.items.length} answered`;
  session.items.forEach((item, position) => {
    const li = document.createElement("li");
    const button = document.createElement("button");
    button.type = "button";
    button.textContent = String(position + 1);
    const state =
      item.answer === null ? "unanswered"
      : session.mode === "practice" ? (item.options[item.answer].correct ? "correct" : "wrong")
      : "answered";
    button.className = `q-dot is-${state}`;
    button.disabled = !canVisit(position);
    button.setAttribute("aria-label", `Question ${position + 1}, ${state}${position === session.index ? ", current" : ""}`);
    if (position === session.index) {
      button.setAttribute("aria-current", "step");
    }
    button.addEventListener("click", () => goTo(position));
    li.append(button);
    els.qNav.append(li);
  });
}

function renderQuestion() {
  const item = session.items[session.index];
  const { question } = item;
  const total = session.items.length;

  els.runMode.textContent = session.mode === "test" ? "Test" : "Practice";
  els.runCount.textContent = `Question ${session.index + 1} of ${total}`;
  const percent = Math.round((answeredCount() / total) * 100);
  els.runFill.style.width = `${percent}%`;
  els.runProgress.setAttribute("aria-valuenow", String(percent));
  els.runProgress.setAttribute("aria-label", `${answeredCount()} of ${total} answered`);
  renderNav();

  els.qTopic.textContent = question.topicNumber ? `Topic ${question.topicNumber} · ${question.topicTitle}` : question.topicTitle;
  els.qText.replaceChildren();
  appendInlineText(els.qText, question.text);
  els.qCode.replaceChildren();
  if (question.code) {
    els.qCode.append(makeCodeBlock(question.code));
  }

  els.qOptions.replaceChildren();
  item.options.forEach((option, index) => {
    const li = document.createElement("li");
    const button = document.createElement("button");
    button.type = "button";
    button.className = "answer";
    button.setAttribute("role", "radio");
    button.setAttribute("aria-checked", String(item.answer === index));
    button.dataset.index = String(index);

    const key = document.createElement("span");
    key.className = "answer-key";
    key.textContent = String(index + 1);
    const text = document.createElement("span");
    text.className = "answer-text";
    appendInlineText(text, option.text);
    const mark = document.createElement("span");
    mark.className = "answer-mark";

    button.append(key, text, mark);
    button.addEventListener("click", () => choose(index));
    li.append(button);
    els.qOptions.append(li);
  });

  els.qFeedback.hidden = true;
  els.qFeedback.className = "feedback";
  els.qFeedback.replaceChildren();
  if (item.locked) {
    reveal(item);
  }

  els.qBack.disabled = session.index === 0;
  updateNext();
  els.qHint.textContent =
    session.mode === "test"
      ? `1–${item.options.length} to answer · ← → to move`
      : `1–${item.options.length} to answer · ← → to move · Enter to continue`;
  els.qText.focus({ preventScroll: true });
}

function updateNext() {
  const item = session.items[session.index];
  const last = session.index === session.items.length - 1;
  els.qNext.textContent = last ? "Finish" : session.mode === "test" && item.answer === null ? "Skip →" : "Next →";
  els.qNext.disabled = session.mode === "practice" && !item.locked;
}

function reveal(item) {
  const buttons = [...els.qOptions.querySelectorAll(".answer")];
  const correct = item.options[item.answer].correct;

  buttons.forEach((button, position) => {
    button.disabled = true;
    const mark = button.querySelector(".answer-mark");
    if (item.options[position].correct) {
      button.classList.add("is-correct");
      mark.textContent = position === item.answer ? "Your answer ✓" : "Correct answer";
    } else if (position === item.answer) {
      button.classList.add("is-wrong");
      mark.textContent = "Your answer ✗";
    }
  });

  els.qFeedback.hidden = false;
  els.qFeedback.classList.toggle("is-wrong", !correct);
  els.qFeedback.replaceChildren();
  const title = document.createElement("strong");
  title.textContent = correct ? "Correct" : "Not quite";
  els.qFeedback.append(title);
  if (item.question.why) {
    const why = document.createElement("span");
    appendInlineText(why, item.question.why);
    els.qFeedback.append(why);
  }
  const actions = document.createElement("div");
  actions.className = "feedback-actions";
  const change = document.createElement("button");
  change.type = "button";
  change.className = "link-button";
  change.textContent = "Change my answer";
  change.addEventListener("click", () => {
    item.answer = null;
    item.locked = false;
    renderQuestion();
  });
  actions.append(change);
  if (!correct) {
    actions.append(reviseLink(item.question, `Revise ${item.question.topicTitle} →`));
  }
  els.qFeedback.append(actions);
}

function choose(index) {
  const item = session.items[session.index];
  if (item.locked) {
    return;
  }
  item.answer = index;

  if (session.mode === "test") {
    els.qOptions.querySelectorAll(".answer").forEach((button, position) => {
      button.setAttribute("aria-checked", String(position === index));
    });
    renderNav();
    updateNext();
    els.qNext.focus();
    return;
  }

  item.locked = true;
  reveal(item);
  renderNav();
  els.runFill.style.width = `${Math.round((answeredCount() / session.items.length) * 100)}%`;
  updateNext();
  els.qNext.focus();
}

function next() {
  if (els.qNext.disabled) {
    return;
  }
  if (session.index === session.items.length - 1) {
    const missing = session.items.length - answeredCount();
    if (missing > 0 && !window.confirm(`${plural(missing, "question")} ${missing === 1 ? "is" : "are"} unanswered and will count as missed. Finish anyway?`)) {
      return;
    }
    finish();
  } else {
    session.reached = Math.max(session.reached, session.index + 1);
    goTo(session.index + 1);
  }
}

function back() {
  goTo(session.index - 1);
}

function quit() {
  if (answeredCount() > 0 && !window.confirm("Leave this quiz? Your answers so far won't be saved.")) {
    return;
  }
  renderSetup();
  show("setup");
}

function summarise() {
  return session.items.map((item) => ({
    ...item,
    correct: item.answer !== null && item.options[item.answer].correct,
  }));
}

function finish() {
  const results = summarise();

  for (const result of results) {
    record(result.question, result.correct);
  }

  const byTopic = new Map();
  for (const result of results) {
    const key = topicKey(result.question);
    const entry = byTopic.get(key) ?? { question: result.question, correct: 0, total: 0 };
    entry.correct += result.correct ? 1 : 0;
    entry.total += 1;
    byTopic.set(key, entry);
  }
  for (const [key, entry] of byTopic) {
    const percent = Math.round((entry.correct / entry.total) * 100);
    store.best[key] = Math.max(store.best[key] ?? 0, percent);
  }
  saveStore();

  renderResult(results, byTopic);
}

function reviewItem(result) {
  const li = document.createElement("li");
  li.className = result.correct ? "is-right" : "is-missed";
  const q = document.createElement("p");
  q.className = "missed-q";
  appendInlineText(q, result.question.text);
  li.append(q);
  if (result.question.code) {
    li.append(makeCodeBlock(result.question.code));
  }
  if (!result.correct) {
    const yours = document.createElement("p");
    yours.className = "yours";
    yours.append("Your answer: ");
    if (result.answer === null) {
      yours.append("not answered");
    } else {
      appendInlineText(yours, result.options[result.answer].text);
    }
    li.append(yours);
  }
  const right = document.createElement("p");
  right.className = "right";
  right.append("Correct answer: ");
  appendInlineText(right, result.options.find((option) => option.correct).text);
  li.append(right);
  if (result.question.why) {
    const why = document.createElement("p");
    why.className = "why";
    appendInlineText(why, result.question.why);
    li.append(why);
  }
  if (!result.correct) {
    const wrap = document.createElement("p");
    wrap.append(reviseLink(result.question, `Revise ${result.question.topicTitle} →`));
    li.append(wrap);
  }
  return li;
}

function renderResult(results, byTopic) {
  const correct = results.filter((result) => result.correct).length;
  const percent = results.length ? Math.round((correct / results.length) * 100) : 0;
  const missed = results.filter((result) => !result.correct);

  const ring = $("#result-ring");
  ring.style.setProperty("--value", percent);
  ring.setAttribute("aria-label", `${percent}% correct`);
  $("#result-percent").textContent = `${percent}%`;
  $("#result-title").textContent = `${correct} of ${results.length} correct`;
  $("#result-message").textContent =
    percent >= 90 ? "Excellent. You know this well."
    : percent >= 70 ? "Good work. Check the misses below."
    : percent >= 50 ? "Getting there. Revisit the topics below."
    : "Keep going. Revise the topics below, then retry the missed questions.";

  const topicsEl = $("#result-topics");
  topicsEl.replaceChildren();
  for (const entry of byTopic.values()) {
    const topicPercent = Math.round((entry.correct / entry.total) * 100);
    const li = document.createElement("li");
    const name = document.createElement("span");
    name.textContent = entry.question.topicNumber ? `${entry.question.topicNumber}. ${entry.question.topicTitle}` : entry.question.topicTitle;
    const bar = document.createElement("span");
    bar.className = "bar";
    const fill = document.createElement("span");
    fill.style.width = `${topicPercent}%`;
    bar.append(fill);
    const score = document.createElement("span");
    score.className = "score";
    score.textContent = `${entry.correct}/${entry.total}`;
    li.append(name, bar, score);
    if (topicPercent < 100) {
      const revise = reviseLink(entry.question, "Revise this topic →");
      revise.className = "revise";
      li.append(revise);
    }
    topicsEl.append(li);
  }

  const missedPanel = $("#missed-panel");
  const list = $("#missed-list");
  const filter = $("#review-filter");
  const filterButtons = [...filter.querySelectorAll("button")];
  filterButtons[0].textContent = `Missed · ${missed.length}`;
  filterButtons[0].disabled = missed.length === 0;
  filterButtons[1].textContent = `All · ${results.length}`;
  $("#missed-title").textContent = "Review answers";
  missedPanel.hidden = results.length === 0;

  function renderReview(which) {
    for (const button of filterButtons) {
      button.setAttribute("aria-pressed", String(button.dataset.filter === which));
    }
    list.replaceChildren();
    for (const result of which === "missed" ? missed : results) {
      list.append(reviewItem(result));
    }
  }
  filter.onclick = (event) => {
    const button = event.target.closest("button[data-filter]");
    if (button && !button.disabled) {
      renderReview(button.dataset.filter);
    }
  };
  renderReview(missed.length ? "missed" : "all");

  const retry = $("#retry-missed");
  retry.hidden = missed.length === 0;
  retry.textContent = `Retry missed · ${missed.length}`;
  retry.onclick = () => startSession(missed.map((result) => result.question), { all: true });

  show("result");
}

function showError(error) {
  els.loading.hidden = true;
  els.error.hidden = false;
  els.error.replaceChildren();
  const title = document.createElement("strong");
  title.textContent = "The quiz could not be loaded.";
  const detail = document.createElement("p");
  detail.textContent = `${error.message}. If you have just added questions, push them to the main branch so the published page can read them.`;
  const retry = document.createElement("button");
  retry.type = "button";
  retry.className = "button";
  retry.textContent = "Try again";
  retry.addEventListener("click", load);
  els.error.append(title, detail, retry);
}

async function load() {
  els.error.hidden = true;
  show("loading");

  try {
    bank = parseQuiz(await fetchText("Quiz"));
  } catch (error) {
    showError(error);
    return;
  }

  buildTopics();

  const params = new URLSearchParams(location.search);
  const requested = params.get("topic");
  if (requested && topicList.some((topic) => topic.key === requested)) {
    store.prefs.topics = [requested];
  }

  renderSetup();

  if (requested && params.get("start") === "1") {
    const pool = selectedQuestions();
    if (pool.length) {
      startSession(pool);
      return;
    }
  }
  show("setup");
}

function initBehaviour() {
  els.modeGroup.addEventListener("click", (event) => {
    const button = event.target.closest("button[data-mode]");
    if (button) {
      store.prefs.mode = button.dataset.mode;
      renderSetup();
    }
  });
  els.countGroup.addEventListener("click", (event) => {
    const button = event.target.closest("button[data-count]");
    if (button) {
      store.prefs.count = Number(button.dataset.count);
      renderSetup();
    }
  });
  $("#pick-all").addEventListener("click", () => {
    store.prefs.topics = topicList.map((topic) => topic.key);
    renderSetup();
  });
  $("#pick-none").addEventListener("click", () => {
    store.prefs.topics = [];
    renderSetup();
  });

  els.start.addEventListener("click", () => startSession(selectedQuestions()));
  els.startMissed.addEventListener("click", () => startSession(missedQuestions(selectedQuestions()), { all: true }));
  els.qNext.addEventListener("click", next);
  els.qBack.addEventListener("click", back);
  $("#quit-quiz").addEventListener("click", quit);
  $("#new-quiz").addEventListener("click", () => {
    renderSetup();
    show("setup");
  });
  $("#reset-history").addEventListener("click", () => {
    if (window.confirm("Clear your quiz history on this device?")) {
      store.stats = {};
      store.best = {};
      saveStore();
      renderSetup();
    }
  });

  document.addEventListener("keydown", (event) => {
    if (els.run.hidden || event.metaKey || event.ctrlKey || event.altKey) {
      return;
    }
    const item = session?.items[session.index];
    const digit = Number(event.key);
    const letter = event.key.length === 1 ? event.key.toLowerCase().charCodeAt(0) - 96 : 0;
    const choice = digit >= 1 ? digit : letter >= 1 && letter <= 5 ? letter : 0;

    if (choice >= 1 && choice <= item.options.length) {
      event.preventDefault();
      choose(choice - 1);
    } else if (event.key === "ArrowLeft") {
      event.preventDefault();
      back();
    } else if (event.key === "ArrowRight") {
      event.preventDefault();
      next();
    } else if (event.key === "Enter" && !document.activeElement?.closest("button, a")) {
      event.preventDefault();
      next();
    }
  });
}

initBehaviour();
load();
