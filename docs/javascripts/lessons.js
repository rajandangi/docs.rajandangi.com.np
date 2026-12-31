(() => {
  // Material 9.8 reads the query on keyup, focus changes and index startup.
  // A paste or virtual keyboard can change the value without a keyup.
  const search = document.querySelector('[data-md-component="search-query"]');
  if (search) {
    const refresh = () => search.dispatchEvent(new Event("keyup"));
    search.addEventListener("input", event => {
      if (!event.isComposing) refresh();
    });
    search.addEventListener("compositionend", refresh);
    // The Clear button resets the form after the reset event, without input.
    search.form?.addEventListener("reset", () => requestAnimationFrame(refresh));
  }

  function button(label, action) {
    const element = document.createElement("button");
    element.type = "button";
    element.textContent = label;
    element.addEventListener("click", action);
    return element;
  }

  // Keep Material's tabs usable with or without the extra step controls.
  for (const tabs of document.querySelectorAll(".tabbed-set")) {
    const inputs = [...tabs.querySelectorAll(":scope > input[type=radio]")];
    if (inputs.length < 2 || !tabs.querySelector(".toon")) continue;
    const bar = document.createElement("div");
    bar.className = "lesson-controls";
    const step = document.createElement("output");
    const index = () => inputs.findIndex(input => input.checked);
    const previous = button("Previous step", () => inputs[index() - 1]?.click());
    const next = button("Next step", () => inputs[index() + 1]?.click());
    function update() {
      const current = index();
      previous.disabled = current <= 0;
      next.disabled = current >= inputs.length - 1;
      step.textContent = (current + 1) + " / " + inputs.length;
    }
    bar.append(previous, step, next);
    tabs.after(bar);
    tabs.addEventListener("change", update);
    update();
  }

  // Use an opaque origin for each run. Only a worker receives the edited code,
  // as a message. It has no DOM and inherits the frame's network restrictions.
  function startWorker() {
    addEventListener("message", event => {
      const source = [
        'const lines = [];',
        'console.log = (...values) => {',
        '  if (lines.length < 100) lines.push(values.map(value =>',
        '    typeof value === "object" ? JSON.stringify(value) : String(value)',
        '  ).join(" ").slice(0, 1000));',
        '};',
        '(async () => {',
        event.data,
        '})().then(() => postMessage(lines.join("\\n") || "No output"),',
        '  error => postMessage(String(error)));'
      ].join("\n");
      const url = URL.createObjectURL(new Blob([source], { type: "text/javascript" }));
      const worker = new Worker(url);
      worker.onmessage = e => parent.postMessage(String(e.data), "*");
      worker.onerror = e => parent.postMessage(e.message || "Could not run code", "*");
    }, { once: true });
  }

  for (const box of document.querySelectorAll(".playground")) {
    const code = box.querySelector("pre code");
    if (!code || !window.Worker) continue;
    const editor = document.createElement("textarea");
    editor.setAttribute("aria-label", "Edit JavaScript");
    editor.spellcheck = false;
    editor.autocapitalize = "off";
    editor.defaultValue = code.textContent.trimEnd();
    editor.rows = editor.defaultValue.split("\n").length + 1;
    const output = document.createElement("output");
    output.setAttribute("aria-label", "Console output");
    const bar = document.createElement("div");
    bar.className = "lesson-controls";
    const run = button("Run code", () => {
      const frame = document.createElement("iframe");
      frame.hidden = true;
      frame.setAttribute("sandbox", "allow-scripts");
      frame.title = "Isolated JavaScript runner";
      frame.srcdoc = `<meta http-equiv="Content-Security-Policy"
        content="default-src 'none'; script-src 'unsafe-inline' blob:; worker-src blob:">
        <script>(${startWorker.toString()})();<\/script>`;
      function finish(message) {
        clearTimeout(timer);
        window.removeEventListener("message", receive);
        frame.remove();
        output.textContent = message;
        run.disabled = reset.disabled = false;
      }
      function receive(event) {
        if (event.source === frame.contentWindow && typeof event.data === "string") {
          finish(event.data.slice(0, 10000));
        }
      }
      run.disabled = reset.disabled = true;
      output.textContent = "Running…";
      const source = editor.value;
      const timer = setTimeout(() => finish("Stopped after 3 seconds."), 3000);
      window.addEventListener("message", receive);
      frame.onload = () => frame.contentWindow.postMessage(source, "*");
      box.append(frame);
    });
    const reset = button("Reset", () => {
      editor.value = editor.defaultValue;
      output.textContent = "";
      editor.focus();
    });
    bar.append(run, reset);
    const label = document.createElement("strong");
    label.textContent = "Edit JavaScript";
    box.replaceChildren(label, editor, bar, output);
  }
})();
