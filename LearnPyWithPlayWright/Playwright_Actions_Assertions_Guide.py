# ================================================================
# PLAYWRIGHT ACTIONS & ASSERTIONS — COMPLETE GUIDE
# How to interact with elements and verify page state
# ================================================================

from playwright.sync_api import sync_playwright, Page, expect

# This is a GUIDE file with examples — not meant to run directly

# ================================================================
# 1. CLICK ACTIONS
# ================================================================

# Simple click
# element = page.get_by_role("button", name="Submit")
# element.click()

# Double click
# element.dblclick()

# Right click (context menu)
# element.click(button="right")

# Click with delay (wait between clicks)
# element.click(delay=500)  # 500ms delay

# Click multiple times
# element.click(click_count=2)

# Click at specific coordinates on element
# element.click(position={"x": 10, "y": 20})

# Force click (even if not visible)
# element.click(force=True)


# ================================================================
# 2. TYPING & TEXT INPUT
# ================================================================

# Fill input (clears first, then types)
# page.get_by_placeholder("Email").fill("user@example.com")

# Type (does not clear, just types)
# page.get_by_placeholder("Search").type("python")

# Clear input field
# page.get_by_role("textbox").clear()

# Type with delay between characters
# page.get_by_placeholder("Email").type("test@mail.com", delay=100)

# Press specific key
# page.get_by_placeholder("Search").press("Enter")

# Press multiple keys (keyboard shortcuts)
# page.keyboard.press("Control+A")  # select all
# page.keyboard.press("Control+C")  # copy
# page.keyboard.press("Control+V")  # paste


# ================================================================
# 3. KEYBOARD ACTIONS
# ================================================================

# Press single key
# page.keyboard.press("Enter")
# page.keyboard.press("Escape")
# page.keyboard.press("Tab")
# page.keyboard.press("ArrowDown")
# page.keyboard.press("ArrowUp")

# Type text via keyboard
# page.keyboard.type("Hello World")

# Keyboard shortcuts
# page.keyboard.press("Control+A")  # Windows: Ctrl+A
# page.keyboard.press("Meta+A")     # Mac: Cmd+A
# page.keyboard.press("Alt+F4")     # Close window


# ================================================================
# 4. MOUSE ACTIONS
# ================================================================

# Hover over element
# page.get_by_role("button").hover()

# Mouse move to coordinates
# page.mouse.move(100, 200)

# Mouse down and up
# page.mouse.down()
# page.mouse.up()

# Drag and drop
# source = page.locator("#draggable")
# target = page.locator("#drop-zone")
# source.drag_to(target)

# Or manual drag
# page.mouse.move(10, 10)
# page.mouse.down()
# page.mouse.move(100, 100)
# page.mouse.up()


# ================================================================
# 5. CHECK / UNCHECK (CHECKBOX & RADIO)
# ================================================================

# Check checkbox
# page.get_by_role("checkbox", name="Accept").check()

# Uncheck checkbox
# page.get_by_role("checkbox", name="Accept").uncheck()

# Toggle checkbox
# page.get_by_role("checkbox").click()  # toggles

# Is checkbox checked?
# is_checked = page.get_by_role("checkbox").is_checked()

# Click radio button (automatically selects it)
# page.get_by_role("radio", name="Option 1").click()


# ================================================================
# 6. SELECT / DROPDOWN
# ================================================================

# Select by value
# page.get_by_label("Country").select_option("US")

# Select by label
# page.get_by_label("Country").select_option(label="United States")

# Select by index (0-indexed)
# page.get_by_label("Country").select_option("0")

# Multiple select
# page.get_by_label("Interests").select_option(["sports", "music"])

# Deselect option
# page.get_by_label("Interests").select_option("")


# ================================================================
# 7. FILE UPLOAD
# ================================================================

# Single file upload
# page.locator("input[type='file']").set_input_files("path/to/file.pdf")

# Multiple files
# page.locator("input[type='file']").set_input_files([
#     "path/to/file1.txt",
#     "path/to/file2.pdf"
# ])

# Upload and then submit
# page.locator("input[type='file']").set_input_files("screenshot.png")
# page.get_by_role("button", name="Upload").click()


# ================================================================
# 8. FOCUS / BLUR
# ================================================================

# Focus on element
# page.get_by_role("textbox").focus()

# Blur (remove focus)
# page.get_by_role("textbox").blur()


# ================================================================
# 9. SCROLL
# ================================================================

# Scroll element into view
# element = page.locator("#section-5")
# element.scroll_into_view()

# Scroll page
# page.evaluate("window.scrollBy(0, 500)")  # scroll down 500px

# Scroll to top
# page.evaluate("window.scrollTo(0, 0)")

# Scroll to bottom
# page.evaluate("window.scrollTo(0, document.body.scrollHeight)")


# ================================================================
# 10. WAIT / DELAYS
# ================================================================

# Wait for milliseconds (avoid using this)
# page.wait_for_timeout(1000)

# Wait for element to be visible (recommended)
# page.get_by_role("button").wait_for(state="visible")

# Wait for element to be hidden
# page.get_by_role("dialog").wait_for(state="hidden")

# Wait for navigation
# with page.expect_navigation():
#     page.get_by_role("link").click()

# Wait for response
# with page.expect_response(lambda response: response.url.endswith("/api/data")):
#     page.get_by_role("button").click()


# ================================================================
# GET TEXT / CONTENT
# ================================================================

# Get text content
# text = page.get_by_role("heading").text_content()
# print(text)  # "Welcome to our site"

# Get inner text (visible text only)
# inner = page.locator(".card").inner_text()

# Get text from multiple elements
# items = page.locator(".list-item").all()
# for item in items:
#     print(item.text_content())

# Get HTML content
# html = page.locator(".content").inner_html()


# ================================================================
# GET ATTRIBUTE
# ================================================================

# Get single attribute
# href = page.get_by_role("link").get_attribute("href")
# title = page.get_by_role("link").get_attribute("title")

# Get data attribute
# user_id = page.locator(".user").get_attribute("data-user-id")

# Get class name
# classes = page.locator("button").get_attribute("class")

# Check if attribute exists
# has_href = page.locator("a").get_attribute("href") is not None


# ================================================================
# COUNT ELEMENTS
# ================================================================

# Count matching elements
# button_count = page.locator("button").count()
# print(f"Found {button_count} buttons")

# Check if any elements match
# has_items = page.locator(".item").count() > 0

# Count rows in table
# row_count = page.locator("table tbody tr").count()


# ================================================================
# CHECK VISIBILITY / EXISTENCE
# ================================================================

# Is element visible?
# is_visible = page.get_by_role("button").is_visible()

# Is element hidden?
# is_hidden = page.get_by_role("button").is_hidden()

# Does element exist (in DOM)?
# exists = page.locator("button").count() > 0

# Is element enabled?
# is_enabled = page.get_by_role("button").is_enabled()

# Is element disabled?
# is_disabled = page.get_by_role("button").is_disabled()


# ================================================================
# CHECK ELEMENT STATE
# ================================================================

# Is element editable?
# is_editable = page.get_by_role("textbox").is_editable()

# Is element checked (checkbox/radio)?
# is_checked = page.get_by_role("checkbox").is_checked()

# Get element value (input, textarea, select)
# value = page.get_by_role("textbox").input_value()


# ================================================================
# ASSERTIONS — EXPECT() SYNTAX (Recommended)
# ================================================================

# Assert element is visible
# expect(page.get_by_role("button")).to_be_visible()

# Assert element is hidden
# expect(page.get_by_role("dialog")).to_be_hidden()

# Assert element is enabled
# expect(page.get_by_role("button")).to_be_enabled()

# Assert element is disabled
# expect(page.get_by_role("button")).to_be_disabled()

# Assert element is checked
# expect(page.get_by_role("checkbox")).to_be_checked()

# Assert element is NOT checked
# expect(page.get_by_role("checkbox")).not_to_be_checked()

# Assert element is editable
# expect(page.get_by_role("textbox")).to_be_editable()

# Assert element is NOT editable
# expect(page.get_by_role("textbox")).not_to_be_editable()

# Assert element is in focus
# expect(page.get_by_role("textbox")).to_be_focused()


# ================================================================
# TEXT ASSERTIONS
# ================================================================

# Assert element contains text
# expect(page.get_by_role("heading")).to_contain_text("Welcome")

# Assert element has exact text
# expect(page.get_by_role("heading")).to_have_text("Welcome to our site")

# Assert input has specific value
# expect(page.get_by_role("textbox")).to_have_value("john@example.com")

# Assert element has class
# expect(page.locator("button")).to_have_class("primary")

# Assert element has attribute
# expect(page.locator("a")).to_have_attribute("href", "/about")

# Assert element has attribute with partial match
# expect(page.locator("a")).to_have_attribute("href", "/about")


# ================================================================
# COUNT ASSERTIONS
# ================================================================

# Assert exact number of elements
# expect(page.locator("button")).to_have_count(3)

# Wait for count to change
# expect(page.locator(".item")).to_have_count(5)


# ================================================================
# PAGE ASSERTIONS
# ================================================================

# Assert page title
# expect(page).to_have_title("Home Page")

# Assert page URL
# expect(page).to_have_url("https://example.com/home")

# Assert page contains text
# expect(page).to_contain_text("Welcome")


# ================================================================
# COMPLETE EXAMPLE — YouTube Search with Assertions
# ================================================================

def complete_example():
    """Real-world example with actions and assertions"""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://www.youtube.com/")
        
        # Assert page loaded
        expect(page).to_have_url("https://www.youtube.com/")
        
        # Find search box
        search_box = page.get_by_placeholder("Search")
        expect(search_box).to_be_visible()
        expect(search_box).to_be_enabled()
        
        # Type search text
        search_box.fill("Python Playwright")
        
        # Assert text was entered
        expect(search_box).to_have_value("Python Playwright")
        
        # Submit search
        search_box.press("Enter")
        page.wait_for_timeout(2000)
        
        # Assert results appear
        results = page.locator("ytd-video-renderer")
        result_count = results.count()
        print(f"Found {result_count} results")
        assert result_count > 0, "No results found"
        
        # Get first result title
        first_result = results.first
        title_text = first_result.text_content()
        print(f"First result: {title_text}")
        
        # Assert first result has text
        expect(first_result).to_contain_text("Playwright")
        
        browser.close()


# ================================================================
# ACTION PRIORITY & BEST PRACTICES
# ================================================================
"""
1. ASSERTIONS (expect) — Most reliable, auto-waits
   expect(page.get_by_role("button")).to_be_visible()

2. Wait methods — Explicit waits
   page.get_by_role("button").wait_for(state="visible")

3. Conditional checks (is_visible(), is_enabled(), etc.)
   if page.get_by_role("button").is_visible():
       page.get_by_role("button").click()

4. Direct actions (only if sure element is ready)
   page.get_by_role("button").click()

5. Implicit waits via fill/click/type
   These methods wait for element to be visible automatically
"""

# ================================================================
# COMMON PATTERNS
# ================================================================

# Login pattern
def login(page, email, password):
    """Common login pattern"""
    page.get_by_label("Email").fill(email)
    page.get_by_label("Password").fill(password)
    page.get_by_role("button", name="Login").click()
    
    # Assert login successful
    expect(page).to_have_url("/dashboard")
    expect(page.get_by_role("heading", name="Dashboard")).to_be_visible()


# Search pattern
def search(page, query):
    """Common search pattern"""
    search_box = page.get_by_placeholder("Search")
    search_box.fill(query)
    search_box.press("Enter")
    
    # Wait for results
    page.locator(".results").wait_for(state="visible")
    
    # Count results
    result_count = page.locator(".result-item").count()
    return result_count


# Form submission pattern
def submit_form(page, data):
    """Common form submission pattern"""
    for field_label, value in data.items():
        page.get_by_label(field_label).fill(value)
    
    page.get_by_role("button", name="Submit").click()
    
    # Assert success
    expect(page.get_by_text("Success")).to_be_visible()


# ================================================================
# PRACTICE EXERCISES
# ================================================================
"""
Exercise 1: Login test
- Navigate to login page
- Enter email and password
- Click login button
- Assert you are on dashboard

Exercise 2: Search and count
- Go to search page
- Enter search term
- Assert results appear
- Count and print number of results

Exercise 3: Form filling
- Fill out multi-step form
- Assert each step loads
- Submit form
- Assert success message

Exercise 4: Table data extraction
- Find table
- Extract all rows
- Get cell values
- Print formatted table

Exercise 5: Dynamic content
- Wait for element to appear
- Check its properties
- Assert content is correct
"""
