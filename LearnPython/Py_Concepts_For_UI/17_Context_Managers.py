# ================================================================
#  CONCEPT 17 — Context Managers (with statement)
#  Why in UI Automation: with sync_playwright() as p:
#                        open files, manage browser/page lifecycle,
#                        timed blocks, database connections
# ================================================================

import time
from contextlib import contextmanager

# ─────────────────────────────────────────
# PART 1: WHAT IS A CONTEXT MANAGER?
# ─────────────────────────────────────────
# A context manager GUARANTEES that setup and teardown happen,
# even if an error occurs in the middle.
#
# Syntax:
#   with <context_manager> as <variable>:
#       <body>
#
# Python automatically calls:
#   __enter__() → on entering the with block
#   __exit__()  → on leaving the block (even if exception)

# ─────────────────────────────────────────
# PART 2: BUILT-IN — File Handling (most common example)
# ─────────────────────────────────────────

# WITHOUT context manager (manual, error-prone)
f = open("test_result.txt", "w")
f.write("Test: Login - PASS\n")
f.write("Test: Search - PASS\n")
f.close()    # ← easy to forget; if error above, file stays open!

# WITH context manager (recommended)
with open("test_result.txt", "a") as f:
    f.write("Test: Logout - PASS\n")
# File is automatically closed here — even if an exception occurred.

# Read back all lines
with open("test_result.txt", "r") as f:
    for line in f:
        print(line.strip())
# Expected:
# Test: Login - PASS
# Test: Search - PASS
# Test: Logout - PASS

# ─────────────────────────────────────────
# PART 3: CUSTOM CONTEXT MANAGER USING A CLASS
# ─────────────────────────────────────────
# Implement __enter__ and __exit__ methods.

class BrowserSession:
    """Simulates browser open/close lifecycle."""

    def __init__(self, browser_name):
        self.browser_name = browser_name

    def __enter__(self):
        print(f"[SETUP]    Launching {self.browser_name} browser")
        self.start_time = time.time()
        return self    # value bound to `as` variable

    def __exit__(self, exc_type, exc_val, exc_tb):
        elapsed = time.time() - self.start_time
        print(f"[TEARDOWN] Closing {self.browser_name} ({elapsed:.3f}s)")
        if exc_type:
            print(f"[ERROR]    Exception occurred: {exc_val}")
        return False   # False = don't suppress the exception

    def navigate(self, url):
        print(f"[ACTION]   Navigating to {url}")

    def click(self, selector):
        print(f"[ACTION]   Clicking {selector}")


# Use the context manager
with BrowserSession("Chromium") as browser:
    browser.navigate("https://example.com/login")
    browser.click("#username")
    browser.click("#login-btn")
# Expected:
# [SETUP]    Launching Chromium browser
# [ACTION]   Navigating to https://example.com/login
# [ACTION]   Clicking #username
# [ACTION]   Clicking #login-btn
# [TEARDOWN] Closing Chromium (0.00xs)

# ─────────────────────────────────────────
# PART 4: __exit__ — Handling Exceptions
# ─────────────────────────────────────────
# __exit__ receives: exc_type, exc_val, exc_tb
#   → None, None, None  if no exception
#   → exception details if something went wrong
# Returning True suppresses the exception.
# Returning False lets the exception propagate.

class SafeStep:
    def __init__(self, step_name):
        self.step_name = step_name

    def __enter__(self):
        print(f"[START] {self.step_name}")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is None:
            print(f"[PASS]  {self.step_name}")
        else:
            print(f"[FAIL]  {self.step_name} — {exc_val}")
        return True    # suppress exception → test continues

with SafeStep("Click Login Button"):
    print("  Performing click...")
    raise TimeoutError("Element not found after 30s")  # simulated failure
    print("  This line is never reached")

print("Execution continues after SafeStep")
# Expected:
# [START] Click Login Button
#   Performing click...
# [FAIL]  Click Login Button — Element not found after 30s
# Execution continues after SafeStep

# ─────────────────────────────────────────
# PART 5: CUSTOM CONTEXT MANAGER USING @contextmanager
# ─────────────────────────────────────────
# Easier way: use @contextmanager decorator from contextlib.
# Everything BEFORE yield → __enter__
# Everything AFTER yield  → __exit__

@contextmanager
def timed_step(step_name):
    print(f"[START] {step_name}")
    start = time.time()
    try:
        yield                          # body of the with block runs here
    except Exception as e:
        print(f"[ERROR] {step_name}: {e}")
        raise
    finally:
        elapsed = time.time() - start
        print(f"[END]   {step_name} ({elapsed:.4f}s)")

with timed_step("Load Dashboard"):
    time.sleep(0.05)                   # simulate work
    print("  Dashboard loaded")
# Expected:
# [START] Load Dashboard
#   Dashboard loaded
# [END]   Load Dashboard (0.05xxs)

# ─────────────────────────────────────────
# PART 6: Playwright Pattern (How it actually looks)
# ─────────────────────────────────────────

PLAYWRIGHT_EXAMPLE = '''
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    # __enter__: starts Playwright
    browser = p.chromium.launch(headless=False)
    page    = browser.new_page()

    page.goto("https://example.com")
    page.fill("#username", "admin")
    page.fill("#password", "pass123")
    page.click("#login-btn")

    print(page.title())

    browser.close()
# __exit__: stops Playwright automatically

# The `with` block GUARANTEES Playwright shuts down cleanly
# even if an exception happens mid-test.
'''

print("\n--- Playwright Context Manager Pattern ---")
print(PLAYWRIGHT_EXAMPLE)

# ─────────────────────────────────────────
# PART 7: NESTED CONTEXT MANAGERS
# ─────────────────────────────────────────

# Open two files at once
with open("test_result.txt", "r") as infile, \
     open("test_summary.txt", "w") as outfile:
    for line in infile:
        outfile.write(f"SUMMARY: {line}")

print("\ntest_summary.txt written.")

# Verify
with open("test_summary.txt", "r") as f:
    print(f.read())
# Expected:
# SUMMARY: Test: Login - PASS
# SUMMARY: Test: Search - PASS
# SUMMARY: Test: Logout - PASS

# ─────────────────────────────────────────
# PART 8: REUSABLE PAGE CONTEXT (Automation Pattern)
# ─────────────────────────────────────────

@contextmanager
def new_page(browser_name="chromium"):
    """Simulates opening and closing a browser page."""
    print(f"[BROWSER] Launch {browser_name}")
    print("[PAGE]    New page opened")
    page = {"url": None, "title": None}   # simulated page object
    try:
        yield page
    finally:
        print(f"[PAGE]    Page closed  (last url: {page['url']})")
        print("[BROWSER] Browser closed")

with new_page("firefox") as page:
    page["url"]   = "https://example.com"
    page["title"] = "Example Domain"
    print(f"  Visited: {page['url']}  Title: {page['title']}")
# Expected:
# [BROWSER] Launch firefox
# [PAGE]    New page opened
#   Visited: https://example.com  Title: Example Domain
# [PAGE]    Page closed  (last url: https://example.com)
# [BROWSER] Browser closed

# ─────────────────────────────────────────
# QUESTIONS
# ─────────────────────────────────────────
"""
 Q1. What two methods must a class implement to be a context manager?
 Q2. What does yield do inside a @contextmanager function?
 Q3. What is the difference between return False and return True in __exit__?
 Q4. Why is with open() better than manually calling f.open() and f.close()?
 Q5. What happens if an exception occurs inside a with block?
 Q6. How does with sync_playwright() as p: work in Playwright?
 Q7. How do you open two files at the same time in one with statement?
 Q8. Write a @contextmanager that prints "Setup" and "Teardown".
 Q9. What does exc_type being None tell you in __exit__?
Q10. When would you return True from __exit__? Give an automation example.
"""

# Cleanup temp files
import os
for fname in ["test_result.txt", "test_summary.txt"]:
    if os.path.exists(fname):
        os.remove(fname)
print("\nTemp files cleaned up. All done!")
