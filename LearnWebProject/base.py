# ================================================================
# LearnWebProject — Local Practice Website
# Open index.html in a browser to use as automation target
# ================================================================
#
# FILES:
#   index.html  — All element types (inputs, buttons, table, modal,
#                 drag-drop, file upload, tabs, accordion, alerts …)
#   styles.css  — Page styling
#   app.js      — Dynamic behaviour (show/hide, counter, tabs, modal …)
#
# HOW TO USE AS PLAYWRIGHT TARGET:
#   from pathlib import Path
#   URL = Path(__file__).parent / "index.html"
#   page.goto(f"file://{URL}")
#
# ELEMENT COVERAGE (matches Playwright_Locators_Guide.py):
#   get_by_text          — headings, paragraphs, badges
#   get_by_placeholder   — username, email, password, search inputs
#   get_by_role          — button, link, heading, textbox, checkbox,
#                          radio, combobox, tab, dialog, navigation …
#   get_by_label         — all labelled inputs
#   get_by_test_id       — every element has data-testid="…"
#   CSS selector         — .btn, #login-form, input[type='file'] …
#   XPath                — //button[@id='btn-primary'] …
#   first / last / nth   — multiple buttons, radio buttons, rows
#   filter               — buttons with has_text, links with .active
#   checkbox             — chk-terms, chk-newsletter, chk-updates
#   radio                — gender & plan fieldsets
#   select / dropdown    — country (single), interests (multiple)
#   table                — #users-table with thead/tbody/tr/td
#   link / anchor        — nav links, breadcrumb links
#   breadcrumb           — .breadcrumb container
#   drag & drop          — #draggable-item → #drop-zone
#   file upload          — single and multiple file inputs
#   modal / dialog       — #modal with open/close buttons
#   tabs                 — Profile / Settings / Security
#   accordion            — 3 items with aria-expanded
#   hover + tooltip      — #btn-tooltip + #tooltip-text
#   hover menu + submenu — #nav-more → #dropdown-submenu
#   dynamic show/hide    — #dynamic-box via show/hide/toggle buttons
#   lazy content         — #lazy-content appears after 2-second delay
#   counter              — #counter-value changes on increment/decrement
#   search filter        — #fruits-list filtered by #search-input
#   browser alerts       — window.alert / confirm / prompt buttons
