# ================================================================
# PLAYWRIGHT LOCATORS — ALL TYPES WITH EXAMPLES
# How to find and interact with elements on web pages
# ================================================================

from playwright.sync_api import sync_playwright, Page

# This is a GUIDE file with examples — not meant to run directly


# ================================================================
# IDE AUTOCOMPLETE DEMO (for suggestions in VS Code)
# ================================================================
def ide_suggestions_demo(page: Page) -> None:
   """Type after page. to see get_by_* suggestions in editor after installed python and pylance extension."""
   page.get_by_test_id("sample-id")
   page.get_by_label("Email")
   page.keyboard.type("hello")

# ================================================================
# 1. TEXT LOCATOR
# ================================================================
# Find element by visible text

# page.get_by_text("Home")
# page.get_by_text("Click Me")
# page.get_by_text("Submit", exact=True)  # exact match only


# ================================================================
# 2. PLACEHOLDER LOCATOR
# ================================================================
# Find input field by placeholder text

# search_box = page.get_by_placeholder("Search")
# search_box = page.get_by_placeholder("Enter your email")


# ================================================================
# 3. ROLE LOCATOR
# ================================================================
# Find element by accessibility role (button, link, heading, etc.)

# button = page.get_by_role("button", name="Submit")
# link = page.get_by_role("link", name="Home")
# heading = page.get_by_role("heading", name="Welcome")
# textbox = page.get_by_role("textbox", name="Email")
# checkbox = page.get_by_role("checkbox", name="Accept Terms")
# radio = page.get_by_role("radio", name="Option 1")
# combobox = page.get_by_role("combobox")  # select dropdown


# ================================================================
# 4. LABEL LOCATOR
# ================================================================
# Find element by associated label text

# email_input = page.get_by_label("Email Address")
# password_input = page.get_by_label("Password")


# ================================================================
# 5. TEST ID LOCATOR
# ================================================================
# Find element by data-testid attribute (most recommended for testing)

# page.get_by_test_id("login-button")
# page.get_by_test_id("user-profile")
# page.get_by_test_id("search-results")


# ================================================================
# 6. CSS SELECTOR LOCATOR
# ================================================================
# Find element by CSS selector (most powerful, less maintainable)

# page.locator(".submit-btn")                    # class
# page.locator("#login-form")                     # id
# page.locator("input[type='email']")             # attribute
# page.locator("div.card > button.primary")       # nested
# page.locator("button:has-text('Submit')")       # has text


# ================================================================
# 7. XPATH LOCATOR
# ================================================================
# Find element by XPath (fragile, avoid when possible)

# page.locator("//button[@id='submit']")
# page.locator("//input[@name='email']")
# page.locator("//div[contains(text(), 'Home')]")


# ================================================================
# 8. FIRST / LAST / NTH LOCATOR
# ================================================================
# When multiple elements match, pick specific one

# first_button = page.get_by_role("button").first
# last_button = page.get_by_role("button").last
# second_button = page.get_by_role("button").nth(1)  # 0-indexed

# Example: YouTube Home has 2 matches, pick first
# home = page.get_by_role("link", name="Home").first
# home.click()


# ================================================================
# 9. FILTER LOCATOR
# ================================================================
# Narrow down by additional conditions

# Example 1: keep only buttons that contain text "Submit"
# submit_button = page.get_by_role("button").filter(has_text="Submit").first
# submit_button.click()

# Example 2: keep only links that contain an element with .active class
# active_link = page.get_by_role("link").filter(has=page.locator(".active")).first
# active_link.click()

# Tip: Use .first when many matches are possible to avoid strict mode errors.

# ================================================================
# 10. CHECKBOX — FIND & INTERACT
# ================================================================

# Check a checkbox
# page.get_by_role("checkbox", name="Accept Terms").check()

# Uncheck a checkbox
# page.get_by_role("checkbox", name="Accept Terms").uncheck()

# Is checked?
# is_checked = page.get_by_role("checkbox", name="Accept Terms").is_checked()


# ================================================================
# 11. RADIO BUTTON — FIND & INTERACT
# ================================================================

# Select a radio button
# page.get_by_role("radio", name="Option 1").click()

# Multiple radio buttons (pick one)
# option2_radio = page.get_by_role("radio", name="Option 2")
# option2_radio.click()
# expect(option2_radio).to_be_checked()

# ================================================================
# 12. SELECT / DROPDOWN — FIND & INTERACT
# ================================================================

# Find select element
# select = page.get_by_label("Country")

# Select by value
# select.select_option("US")

# Select by label text
# select.select_option(label="United States")

# Get all options
# options = select.locator("option")
# all_options_count = options.count()


# ================================================================
# 13. MULTIPLE SELECT
# ================================================================

# Select multiple options
# select = page.get_by_label("Interests")
# select.select_option(["sports", "music", "coding"])

# Deselect an option
# select.click()
# page.get_by_role("option", name="Sports").click()


# ================================================================
# 14. TABLE — FIND ROW & CELL
# ================================================================

# Find table
# table = page.locator("table")

# Find specific cell
# cell = table.locator("tbody tr:nth-child(2) td:nth-child(3)")
# cell.text_content()  # read cell value

# Find row by text
# row = table.locator("tr", has_text="John")
# row.click()

# Get cell in a row
# cell_in_row = row.locator("td:nth-child(2)")  # 2nd column


# ================================================================
# 15. LINK / ANCHOR
# ================================================================

# Find link by text
# page.get_by_role("link", name="Home").click()

# Find link by href attribute
# page.locator("a[href='/about']").click()

# Find link with exact text match
# page.get_by_text("Logout", exact=True).click()


# ================================================================
# 16. BREADCRUMB — NAVIGATE HIERARCHY
# ================================================================

# Find breadcrumb container
# breadcrumb = page.locator(".breadcrumb")

# Get all breadcrumb items
# items = breadcrumb.locator("a").all()

# Click specific breadcrumb item
# page.locator(".breadcrumb a", has_text="Home").click()


# ================================================================
# 17. DRAG & DROP
# ================================================================

# Drag element to another location
# source = page.locator("#draggable-item")
# target = page.locator("#drop-zone")
# source.drag_to(target)

# Or programmatically:
# page.drag_and_drop("#draggable", "#drop-target")


# ================================================================
# 18. FILE UPLOAD
# ================================================================

# Upload file via input
# page.locator("input[type='file']").set_input_files("path/to/file.txt")

# Multiple files
# page.locator("input[type='file']").set_input_files([
#     "path/to/file1.txt",
#     "path/to/file2.txt"
# ])


# ================================================================
# 19. MODAL / DIALOG
# ================================================================

# Find modal/dialog element
# modal = page.locator(".modal")

# Check if visible
# is_visible = modal.is_visible()

# Find button inside modal
# page.locator(".modal button", has_text="OK").click()

# Close modal
# page.locator(".modal .close-btn").click()


# ================================================================
# 20. TAB / NAVIGATION
# ================================================================

# Click tab
# page.get_by_role("tab", name="Settings").click()

# Get active tab content
# active_content = page.locator(".tab-content.active")


# ================================================================
# 21. FIND BY PARENT ELEMENT
# ================================================================

# Find button inside a form
# form = page.locator("#login-form")
# submit_btn = form.locator("button")

# Or in one line
# page.locator("#login-form button").click()


# ================================================================
# 22. FIND BY SIBLING
# ================================================================

# Find element next to another
# label = page.get_by_text("Email")
# input_field = label.locator(".. >> input")  # parent >> sibling

# Or use xpath
# page.locator("//label[text()='Email']/following-sibling::input")


# ================================================================
# 23. VISIBLE / HIDDEN CHECK
# ================================================================

# Check if element is visible
# is_visible = page.get_by_role("button").is_visible()

# Check if element is hidden
# is_hidden = page.get_by_role("button").is_hidden()

# Wait for element to be visible
# page.get_by_role("button").wait_for(state="visible")


# ================================================================
# 24. GET TEXT CONTENT
# ================================================================

# Get all text from element
# text = page.get_by_role("heading").text_content()

# Get inner text
# inner_text = page.locator(".card").inner_text()


# ================================================================
# 25. GET ATTRIBUTE
# ================================================================

# Get attribute value
# href = page.locator("a").get_attribute("href")
# placeholder = page.locator("input").get_attribute("placeholder")
# data_id = page.locator(".item").get_attribute("data-id")


# ================================================================
# 26. HOVER + TOOLTIP
# ================================================================

# Hover over an icon/button to reveal tooltip
# help_icon = page.get_by_role("button", name="Help")
# help_icon.hover()

# Validate tooltip text appears
# tooltip = page.get_by_role("tooltip")
# tooltip.wait_for(state="visible")
# assert tooltip.inner_text() == "Need help?"

# Alternate pattern when tooltip is plain text
# page.get_by_text("Need help?").wait_for(state="visible")


# ================================================================
# 27. HOVER MENU + CLICK SUBMENU
# ================================================================

# Hover parent menu to open submenu panel
# products_menu = page.get_by_role("menuitem", name="Products")
# products_menu.hover()

# Click submenu entry after panel opens
# page.get_by_role("menuitem", name="Pricing").click()

# Safer pattern: scope submenu click inside the opened menu container
# menu_panel = page.locator(".menu-panel").filter(has_text="Products")
# menu_panel.get_by_role("link", name="Pricing").click()

# If submenu appears with animation, wait for visible state
# page.get_by_role("menuitem", name="Pricing").wait_for(state="visible")
# page.get_by_role("menuitem", name="Pricing").click()


# ================================================================
# 28. AUTO COMPLETE WIDGET
# ================================================================

# Type to trigger suggestion list
# auto_input = page.get_by_test_id("autocomplete-input")
# auto_input.fill("py")

# Click one suggestion
# page.get_by_test_id("auto-python").click()

# Validate selection text
# page.get_by_test_id("autocomplete-result").wait_for(state="visible")
# assert "Python" in page.get_by_test_id("autocomplete-result").inner_text()


# ================================================================
# 29. DATE PICKER WIDGET
# ================================================================

# Set date directly
# date_input = page.get_by_test_id("widget-date-picker")
# date_input.fill("2026-07-12")

# Or click helper buttons
# page.get_by_test_id("btn-set-today").click()
# page.get_by_test_id("btn-clear-date").click()

# Validate result text
# assert "Date selected" in page.get_by_test_id("date-picker-result").inner_text()


# ================================================================
# 30. SLIDER WIDGET
# ================================================================

# Fill range input by value
# slider = page.get_by_test_id("widget-slider")
# slider.fill("75")

# Verify value label
# assert page.get_by_test_id("widget-slider-value").inner_text() == "75"


# ================================================================
# 31. PROGRESS BAR WIDGET
# ================================================================

# Start progress animation
# page.get_by_test_id("btn-progress-start").click()

# Wait until progress reaches 100 using aria-valuenow
# page.get_by_test_id("progress-fill").wait_for(state="visible")
# page.wait_for_function(
#     "() => document.querySelector('[data-testid=\"progress-fill\"]').getAttribute('aria-valuenow') === '100'"
# )

# Reset progress
# page.get_by_test_id("btn-progress-reset").click()


# ================================================================
# 32. MENU WIDGET
# ================================================================

# Click main menu item
# page.get_by_test_id("menu-dashboard").click()

# Hover parent and click submenu item
# page.get_by_test_id("menu-settings").hover()
# page.get_by_test_id("submenu-security").click()

# Validate selected menu text
# assert "Security" in page.get_by_test_id("menu-result").inner_text()


# ================================================================
# 34. DOWNLOAD DUMMY IMAGE FILE
# ================================================================

# Recommended pattern: wait for download event then click link
# with page.expect_download() as download_info:
#     page.get_by_test_id("download-dummy-image").click()
# download = download_info.value
# assert download.suggested_filename == "dummy-image.svg"


# ================================================================
# 35. PASTE IMAGE UI CASE
# ================================================================

# Open paste area and validate placeholder text
# paste_zone = page.get_by_test_id("paste-image-zone")
# paste_zone.click()

# Manual step: copy any image and press Ctrl+V inside paste area
# After paste, verify preview and result status
# preview = page.get_by_test_id("pasted-image-preview")
# preview.wait_for(state="visible")
# assert page.get_by_test_id("paste-image-result").is_visible()

# Clear pasted image
# page.get_by_test_id("btn-clear-pasted-image").click()
# preview.wait_for(state="hidden")


# ================================================================
# COMPLETE EXAMPLE — YouTube Search Automation
# ================================================================

def youtube_search_example():
    """Real-world example using multiple locator types"""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://www.youtube.com/")
        
        # Find search box by placeholder (recommended)
        search_box = page.get_by_placeholder("Search")
        search_box.click()
        search_box.fill("Python Playwright")
        search_box.press("Enter")
        
        # Wait for results
        page.wait_for_timeout(3000)
        
        # Find video by text (first video with specific text)
        video = page.get_by_role("link").filter(has_text="Playwright").first
        video.click()
        
        page.wait_for_timeout(5000)
        browser.close()


# ================================================================
# LOCATOR PRIORITY (Best to Worst)
# ================================================================
"""
1. data-testid (if available) — most reliable
   page.get_by_test_id("button-id")

2. Role-based locators — semantic, stable
   page.get_by_role("button", name="Submit")

3. Text/Label — user-visible, stable
   page.get_by_text("Home")
   page.get_by_label("Email")

4. Placeholder — stable for inputs
   page.get_by_placeholder("Search")

5. CSS Class — reasonably stable
   page.locator(".submit-button")

6. ID selector — stable if not changed
   page.locator("#login-btn")

7. XPath — AVOID (fragile, breaks easily)
   page.locator("//button[@id='submit']")

8. Full XPath — WORST (changes with every HTML change)
   page.locator("/html/body/div[1]/button[2]")
"""


# ================================================================
# PRACTICE EXERCISE
# ================================================================
"""
Go to any website and try to find these elements using different locators:
1. Login button — use get_by_role()
2. Search box — use get_by_placeholder()
3. Header link — use get_by_text()
4. Accept checkbox — use get_by_role() with checkbox
5. Language dropdown — use get_by_label() and select_option()
6. Any hidden element — check is_hidden()
"""
