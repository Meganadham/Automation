# LearnWebProject - Local UI Practice Site for Playwright

This project is a local web application built for UI automation learning.

Goal:
- Create a stable automation target on your own machine.
- Avoid failures caused by real production UI changes.
- Practice all important Playwright locator types in one place.

## Why this project is useful

Real websites change frequently (DOM updates, attribute changes, redesigns).
That breaks automation scripts over time.

This local site gives you:
- Stable HTML structure
- Predictable attributes (`id`, `name`, `class`, `data-testid`, `aria-*`)
- Static + dynamic UI elements for realistic test practice

## Project files

- `index.html` -> All element types for locator practice
- `styles.css` -> Styling
- `app.js` -> Dynamic behavior (modal, tabs, show/hide, drag-drop, etc.)
- `base.py` -> Quick reference notes

## How to run locally

From project folder:

```bash
cd /home/meganadhamtv/Documents/Automation/LearnWebProject
python3 -m http.server 1234
```

Open browser:

```bash
xdg-open http://localhost:1234
```

## Optional: custom local domain (local DNS)

If you want URL like `http://megaqa.in:1234` instead of localhost:

```bash
echo "127.0.0.1  megaqa.in" | sudo tee -a /etc/hosts
```

Verify:

```bash
grep "megaqa.in" /etc/hosts
```

Open:

```bash
xdg-open http://megaqa.in:1234
```

Notes:
- `/etc/hosts` is machine-local DNS mapping.
- This change affects only your machine.
- Port `1234` is still required while server runs on port 1234.

## Use this URL in Playwright

Example:

```python
URL = "http://megaqa.in:1234"
page.goto(URL)
```

## Locator coverage available in this site

You can practice all of these:

- `get_by_text`
- `get_by_placeholder`
- `get_by_role`
- `get_by_label`
- `get_by_test_id`
- CSS selector locators
- XPath locators
- `first`, `last`, `nth`
- `filter(has_text=...)`, `filter(has=...)`

UI element coverage includes:
- Buttons (normal + disabled)
- Input fields (text, email, password, number, date, search)
- Widget list from UI libraries: Accordion, Auto Complete, Date Picker, Slider, Progress Bar, Tabs, Tool Tips, Menu, Select Menu
- Textarea
- Checkboxes
- Radio buttons
- Single select + multi-select dropdown
- Table (header, rows, cells, row actions)
- Links + breadcrumb
- Hover tooltip
- Hover menu + submenu
- Tabs
- Accordion
- Modal dialog
- Browser alert / confirm / prompt
- Drag and drop
- Dummy image download link (`assets/dummy-image.svg`)
- File upload (single and multiple)
- Paste image from clipboard with preview and clear actions
- Dynamic show/hide elements
- Delayed/lazy content loading
- Counter value changes
- Dynamic filtered list

Cleanup note:
- Repeated date/range fields were removed from the login form.
- Date Picker and Slider are kept in the dedicated Widgets section.

## Suggested learning path

1. Start with reliable locators:
	- `get_by_role`
	- `get_by_label`
	- `get_by_test_id`
2. Then practice CSS/XPath as fallback.
3. Handle dynamic waits correctly:
	- wait for visible
	- wait for hidden
	- wait for text change
4. Practice interactions:
	- form fill and submit
	- check/uncheck
	- radio select
	- select options
	- modal open/close
	- drag-drop
	- file upload
5. Add assertions after each action.

## Stability best practices for future-proof tests

- Prefer `data-testid` for critical elements.
- Keep locator strategy priority:
  1) role/label/testid
  2) text
  3) CSS
  4) XPath (last resort)
- Avoid deeply nested brittle selectors.
- Use explicit waits for dynamic UI changes.
- Keep test data deterministic.
- Group reusable locators in page-object classes.

## Troubleshooting

If page does not open:
- Confirm server is running.
- Confirm correct URL and port.
- Check hosts entry for custom domain.

If Playwright test fails:
- Verify locator still matches element attributes.
- Confirm element state (visible, enabled, attached).
- Add appropriate waits for dynamic sections.

## Stop local server

If running in foreground, use `Ctrl+C`.

If running in background, find and stop process:

```bash
ps -ef | grep "http.server 1234"
kill <PID>
```

---

This project is intended as a long-term automation practice sandbox.
You can safely update UI and test scripts together as your learning grows.
