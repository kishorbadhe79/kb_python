const BASE_URL = "https://raw.githubusercontent.com/kishorbadhe79/kb_python/main/Python_Applications/Assignments";

const KEYWORDS = "def|return|if|elif|else|for|while|in|import|from|as|pass|and|or|not|True|False|None|global|class|try|except|with|lambda";
const BUILTINS = "print|input|int|float|str|len|range|type|id|list|set|dict|tuple";
const TOKEN_PATTERN = new RegExp(
  `(#.*)|("(?:[^"\\\\\\n]|\\\\.)*"|'(?:[^'\\\\\\n]|\\\\.)*')|\\b(def)(\\s+)([A-Za-z_]\\w*)|\\b(${KEYWORDS})\\b|\\b(${BUILTINS})\\b(?=\\()|\\b(\\d+(?:\\.\\d+)?)\\b`,
  "g",
);

function span(className, text) {
  const node = document.createElement("span");
  node.className = className;
  node.textContent = text;
  return node;
}

function slugify(text) {
  return text.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
}

function appendInlineText(parent, text) {
  for (const token of text.split(/(`[^`]+`|\*\*[^*]+\*\*)/g)) {
    if (token.startsWith("`") && token.endsWith("`") && token.length > 1) {
      const code = document.createElement("code");
      code.textContent = token.slice(1, -1);
      parent.append(code);
    } else if (token.startsWith("**") && token.endsWith("**") && token.length > 3) {
      const strong = document.createElement("strong");
      strong.textContent = token.slice(2, -2);
      parent.append(strong);
    } else if (token) {
      parent.append(document.createTextNode(token));
    }
  }
}

function highlight(code) {
  const fragment = document.createDocumentFragment();
  let last = 0;
  TOKEN_PATTERN.lastIndex = 0;

  for (let match = TOKEN_PATTERN.exec(code); match; match = TOKEN_PATTERN.exec(code)) {
    fragment.append(document.createTextNode(code.slice(last, match.index)));
    const [, comment, string, defKeyword, space, name, keyword, builtin, number] = match;

    if (comment) {
      fragment.append(span("tok-com", comment));
    } else if (string) {
      fragment.append(span("tok-str", string));
    } else if (defKeyword) {
      fragment.append(span("tok-kw", defKeyword), document.createTextNode(space), span("tok-fn", name));
    } else if (keyword) {
      fragment.append(span("tok-kw", keyword));
    } else if (builtin) {
      fragment.append(span("tok-bi", builtin));
    } else {
      fragment.append(span("tok-num", number));
    }
    last = match.index + match[0].length;
  }

  fragment.append(document.createTextNode(code.slice(last)));
  return fragment;
}

function makeCodeBlock(source) {
  const wrapper = document.createElement("div");
  wrapper.className = "code-block";

  const bar = document.createElement("div");
  bar.className = "code-bar";
  const label = document.createElement("span");
  label.textContent = "Python";
  const copy = document.createElement("button");
  copy.type = "button";
  copy.className = "copy-button";
  copy.textContent = "Copy";
  copy.setAttribute("aria-label", "Copy code example");
  copy.addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(source);
      copy.textContent = "Copied ✓";
    } catch {
      copy.textContent = "Press ⌘/Ctrl+C";
    }
    setTimeout(() => {
      copy.textContent = "Copy";
    }, 1600);
  });
  bar.append(label, copy);

  const pre = document.createElement("pre");
  pre.tabIndex = 0;
  const code = document.createElement("code");
  code.append(highlight(source));
  pre.append(code);

  wrapper.append(bar, pre);
  return wrapper;
}

async function fetchText(name) {
  const isLocal = ["localhost", "127.0.0.1", ""].includes(location.hostname);
  const local = new URL(`../Python_Applications/Assignments/${name}`, location.href).href;
  const remote = `${BASE_URL}/${encodeURIComponent(name)}`;
  const sources = isLocal ? [local, remote] : [remote, local];
  const failures = [];

  for (const source of sources) {
    try {
      const response = await fetch(source);
      if (!response.ok) {
        throw new Error(`${response.status} from ${source}`);
      }
      return await response.text();
    } catch (error) {
      failures.push(error.message);
    }
  }
  throw new Error(failures.join(" · "));
}

function hashString(text) {
  let hash = 5381;
  for (let index = 0; index < text.length; index += 1) {
    hash = ((hash << 5) + hash + text.charCodeAt(index)) | 0;
  }
  return (hash >>> 0).toString(36);
}

// Parses the quiz bank format described at the top of Assignments/Quiz.
function parseQuiz(text) {
  const questions = [];
  const warnings = [];
  const lines = text.split(/\r?\n/);
  let topic = null;
  let current = null;
  let field = null;

  const finish = () => {
    if (!current) {
      return;
    }
    const correct = current.options.filter((option) => option.correct).length;
    if (!topic) {
      warnings.push(`Line ${current.line}: question is not under a "## N. Topic" heading.`);
    } else if (current.options.length < 2 || correct !== 1) {
      warnings.push(`Line ${current.line}: needs 2+ options and exactly one "+" correct answer.`);
    } else {
      current.id = hashString(`${topic.number}|${current.text}|${current.code ?? ""}`);
      current.topicNumber = topic.number;
      current.topicTitle = topic.title;
      current.topicSlug = topic.slug;
      current.why = current.why.trim();
      questions.push(current);
    }
    current = null;
    field = null;
  };

  for (let index = 0; index < lines.length; index += 1) {
    const line = lines[index];
    const trimmed = line.trim();

    const heading = trimmed.match(/^##\s+(?:(\d+)\.\s+)?(.+)$/);
    if (heading) {
      finish();
      topic = { number: heading[1] ? Number(heading[1]) : null, title: heading[2], slug: slugify(heading[2]) };
      continue;
    }
    if (/^#(\s|$)/.test(trimmed) || trimmed === "") {
      continue;
    }

    if (trimmed.startsWith("Q:")) {
      finish();
      current = { text: trimmed.slice(2).trim(), code: null, options: [], why: "", line: index + 1 };
      field = "text";
      continue;
    }
    if (!current) {
      continue;
    }

    if (trimmed.startsWith("```")) {
      const codeLines = [];
      index += 1;
      while (index < lines.length && lines[index].trim() !== "```") {
        codeLines.push(lines[index]);
        index += 1;
      }
      current.code = codeLines.join("\n");
      field = null;
    } else if (/^[+-]\s+/.test(trimmed)) {
      current.options.push({ text: trimmed.slice(1).trim(), correct: trimmed[0] === "+" });
      field = "option";
    } else if (trimmed.startsWith("Why:")) {
      current.why = trimmed.slice(4).trim();
      field = "why";
    } else if (field === "text") {
      current.text += ` ${trimmed}`;
    } else if (field === "why") {
      current.why += ` ${trimmed}`;
    } else if (field === "option") {
      const last = current.options[current.options.length - 1];
      last.text += ` ${trimmed}`;
    }
  }
  finish();

  return { questions, warnings };
}
