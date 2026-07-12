// ================================================================
// PLAYWRIGHT PRACTICE PAGE — app.js
// Dynamic behaviour for all interactive elements
// ================================================================

// ── ALERT / CONFIRM / PROMPT ────────────────────────────────────
function triggerAlert() {
  window.alert("This is a simple alert dialog.");
  document.getElementById("alert-result").textContent = "Alert dismissed.";
}

function triggerConfirm() {
  const result = window.confirm("Do you confirm this action?");
  document.getElementById("alert-result").textContent =
    result ? "Confirmed: OK clicked." : "Confirmed: Cancel clicked.";
}

function triggerPrompt() {
  const value = window.prompt("Enter your name:", "Playwright");
  document.getElementById("alert-result").textContent =
    value !== null ? `Prompt value: "${value}"` : "Prompt cancelled.";
}

// ── LOGIN FORM SUBMIT ───────────────────────────────────────────
document.addEventListener("DOMContentLoaded", () => {
  const loginForm = document.getElementById("login-form");
  if (loginForm) {
    loginForm.addEventListener("submit", (event) => {
      event.preventDefault();
      const username = document.getElementById("username").value.trim();
      const email    = document.getElementById("email").value.trim();
      const result   = document.getElementById("form-result");
      if (!username || !email) {
        result.style.color = "#e53e3e";
        result.textContent = "Username and Email are required.";
      } else {
        result.style.color = "#38a169";
        result.textContent = `Form submitted! Hello, ${username} (${email}).`;
      }
    });
  }
});

// ── SHOW / HIDE / TOGGLE BOX ────────────────────────────────────
function showBox() {
  document.getElementById("dynamic-box").classList.remove("hidden");
}

function hideBox() {
  document.getElementById("dynamic-box").classList.add("hidden");
}

function toggleBox() {
  document.getElementById("dynamic-box").classList.toggle("hidden");
}

// ── LAZY LOADED CONTENT (2-second delay) ───────────────────────
function loadContent() {
  const btn     = document.getElementById("btn-load-content");
  const content = document.getElementById("lazy-content");
  btn.disabled  = true;
  btn.textContent = "Loading…";
  setTimeout(() => {
    content.classList.remove("hidden");
    btn.textContent = "Loaded ✓";
  }, 2000);
}

// ── COUNTER ─────────────────────────────────────────────────────
let counterValue = 0;

function updateCounter() {
  document.getElementById("counter-value").textContent = counterValue;
}

function increment() {
  counterValue += 1;
  updateCounter();
}

function decrement() {
  counterValue -= 1;
  updateCounter();
}

function resetCounter() {
  counterValue = 0;
  updateCounter();
}

// ── SEARCH / FILTER FRUITS ──────────────────────────────────────
function filterFruits(query) {
  const items = document.querySelectorAll(".fruit-item");
  const q     = query.toLowerCase().trim();
  items.forEach((item) => {
    const text = item.dataset.value.toLowerCase();
    item.classList.toggle("filtered-out", q !== "" && !text.includes(q));
  });
}

// ── AUTO COMPLETE ───────────────────────────────────────────────
function filterAutocomplete(query) {
  const list  = document.getElementById("autocomplete-list");
  const items = document.querySelectorAll(".autocomplete-item");
  const q     = query.toLowerCase().trim();

  let visibleCount = 0;
  items.forEach((item) => {
    const match = item.dataset.value.toLowerCase().includes(q);
    item.classList.toggle("filtered-out", q !== "" && !match);
    if (q !== "" && match) visibleCount += 1;
  });

  list.classList.toggle("hidden", q === "" || visibleCount === 0);
}

function selectAutocomplete(value) {
  const input  = document.getElementById("autocomplete-input");
  const list   = document.getElementById("autocomplete-list");
  const result = document.getElementById("autocomplete-result");

  input.value = value;
  list.classList.add("hidden");
  result.textContent = `Selected: ${value}`;
}

// ── DATE PICKER ────────────────────────────────────────────────
function onDatePicked(dateValue) {
  const result = document.getElementById("date-picker-result");
  result.textContent = dateValue ? `Date selected: ${dateValue}` : "No date selected.";
}

function setTodayDate() {
  const input = document.getElementById("widget-date-picker");
  const today = new Date().toISOString().split("T")[0];
  input.value = today;
  onDatePicked(today);
}

function clearDate() {
  const input = document.getElementById("widget-date-picker");
  input.value = "";
  onDatePicked("");
}

// ── SLIDER WIDGET ───────────────────────────────────────────────
function updateWidgetSlider(value) {
  document.getElementById("widget-slider-value").textContent = value;
}

// ── PROGRESS BAR ────────────────────────────────────────────────
let progressValue = 0;
let progressTimer = null;

function renderProgress() {
  const fill = document.getElementById("progress-fill");
  const text = document.getElementById("progress-value");
  fill.style.width = `${progressValue}%`;
  fill.setAttribute("aria-valuenow", String(progressValue));
  text.textContent = `${progressValue}%`;
}

function startProgress() {
  if (progressTimer) return;
  const startBtn = document.getElementById("btn-progress-start");
  startBtn.disabled = true;

  progressTimer = setInterval(() => {
    progressValue = Math.min(progressValue + 5, 100);
    renderProgress();

    if (progressValue >= 100) {
      clearInterval(progressTimer);
      progressTimer = null;
      startBtn.disabled = false;
    }
  }, 200);
}

function resetProgress() {
  const startBtn = document.getElementById("btn-progress-start");
  if (progressTimer) {
    clearInterval(progressTimer);
    progressTimer = null;
  }
  progressValue = 0;
  renderProgress();
  startBtn.disabled = false;
}

// ── MENU + SELECT MENU ──────────────────────────────────────────
function onMenuSelect(value) {
  document.getElementById("menu-result").textContent = `Menu selected: ${value}`;
}

// ── TABS ─────────────────────────────────────────────────────────
function showTab(tabName) {
  document.querySelectorAll(".tab-content").forEach((panel) => {
    panel.classList.remove("active");
  });
  document.querySelectorAll(".tab-btn").forEach((btn) => {
    btn.classList.remove("active");
    btn.setAttribute("aria-selected", "false");
  });

  const activePanel = document.getElementById(`tab-content-${tabName}`);
  const activeBtn   = document.getElementById(`tab-${tabName}`);

  if (activePanel) activePanel.classList.add("active");
  if (activeBtn)   {
    activeBtn.classList.add("active");
    activeBtn.setAttribute("aria-selected", "true");
  }
}

// ── ACCORDION ────────────────────────────────────────────────────
function toggleAccordion(index) {
  const btn   = document.getElementById(`accordion-btn-${index}`);
  const panel = document.getElementById(`accordion-panel-${index}`);
  const isOpen = btn.getAttribute("aria-expanded") === "true";

  btn.setAttribute("aria-expanded", String(!isOpen));
  panel.classList.toggle("open", !isOpen);
}

// ── MODAL ─────────────────────────────────────────────────────────
function openModal() {
  document.getElementById("modal-overlay").classList.remove("hidden");
  document.getElementById("modal-input").focus();
}

function closeModal() {
  document.getElementById("modal-overlay").classList.add("hidden");
}

// Close modal when clicking on the overlay backdrop (outside modal)
document.addEventListener("DOMContentLoaded", () => {
  const overlay = document.getElementById("modal-overlay");
  if (overlay) {
    overlay.addEventListener("click", (event) => {
      if (event.target === overlay) closeModal();
    });
  }

  const autocompleteInput = document.getElementById("autocomplete-input");
  if (autocompleteInput) {
    autocompleteInput.addEventListener("focus", () => {
      if (autocompleteInput.value.trim() !== "") {
        filterAutocomplete(autocompleteInput.value);
      }
    });
  }

  document.addEventListener("click", (event) => {
    const target = event.target;
    const input  = document.getElementById("autocomplete-input");
    const list   = document.getElementById("autocomplete-list");
    if (!input || !list) return;
    if (target === input || list.contains(target)) return;
    list.classList.add("hidden");
  });

  renderProgress();
});

// ── DRAG & DROP ───────────────────────────────────────────────────
function onDragStart(event) {
  event.dataTransfer.setData("text/plain", event.target.id);
  event.target.classList.add("dragging");
  event.target.setAttribute("aria-grabbed", "true");
}

function onDragEnd(event) {
  event.target.classList.remove("dragging");
  event.target.setAttribute("aria-grabbed", "false");
}

function onDragOver(event) {
  event.preventDefault();
  event.currentTarget.classList.add("drag-over");
}

function onDrop(event) {
  event.preventDefault();
  const zone       = event.currentTarget;
  const draggedId  = event.dataTransfer.getData("text/plain");
  const dragged    = document.getElementById(draggedId);

  zone.classList.remove("drag-over");
  zone.classList.add("dropped");
  zone.textContent = "Dropped! ✓";

  if (dragged) dragged.style.opacity = "0.4";

  document.getElementById("drag-result").textContent =
    `"${draggedId}" was successfully dropped into the drop zone.`;
}

// ── FILE UPLOAD — show file names ─────────────────────────────────
function showFileName(input, outputId) {
  const output = document.getElementById(outputId);
  const files  = Array.from(input.files);
  if (files.length === 0) {
    output.textContent = "";
    return;
  }
  output.textContent = files.length === 1
    ? `Selected: ${files[0].name}`
    : `Selected ${files.length} files: ${files.map(f => f.name).join(", ")}`;
}

// ── PASTE IMAGE FROM CLIPBOARD ──────────────────────────────────
let pastedImageUrl = "";

function handleImagePaste(event) {
  const result = document.getElementById("paste-image-result");
  const preview = document.getElementById("pasted-image-preview");
  const items = event.clipboardData?.items || [];

  const imageItem = Array.from(items).find((item) => item.type.startsWith("image/"));
  if (!imageItem) {
    result.textContent = "No image found in clipboard. Copy an image and paste again.";
    return;
  }

  event.preventDefault();
  const file = imageItem.getAsFile();
  if (!file) {
    result.textContent = "Clipboard image was detected but could not be read.";
    return;
  }

  if (pastedImageUrl) {
    URL.revokeObjectURL(pastedImageUrl);
  }

  pastedImageUrl = URL.createObjectURL(file);
  preview.src = pastedImageUrl;
  preview.classList.remove("hidden");
  result.textContent = `Pasted image detected: ${file.type}, ${file.size} bytes.`;
}

function clearPastedImage() {
  const preview = document.getElementById("pasted-image-preview");
  const result = document.getElementById("paste-image-result");
  const zone = document.getElementById("paste-image-zone");

  if (pastedImageUrl) {
    URL.revokeObjectURL(pastedImageUrl);
    pastedImageUrl = "";
  }

  preview.removeAttribute("src");
  preview.classList.add("hidden");
  zone.textContent = "Click here and paste an image from clipboard.";
  result.textContent = "Pasted image cleared.";
}
