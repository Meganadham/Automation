# ================================================================
#  CONCEPT 07 — FUNCTIONS
#  Why in UI Automation: reusable actions — login, click, navigate
# ================================================================

# ── WHY FUNCTIONS? ───────────────────────────────────────────────
# Without functions: copy-paste the same 5 lines in every test
# With functions:    write once, call anywhere

# ── BASIC FUNCTION ───────────────────────────────────────────────
def greet():
    print("Hello from automation!")

greet()    # Hello from automation!

# ── FUNCTION WITH PARAMETERS ─────────────────────────────────────
def navigate(url):
    print(f"Navigating to: {url}")

navigate("https://example.com/login")
# Navigating to: https://example.com/login

navigate("https://example.com/home")
# Navigating to: https://example.com/home

# ── FUNCTION WITH RETURN VALUE ───────────────────────────────────
def get_full_url(base_url, path):
    return f"{base_url}/{path}"

url = get_full_url("https://example.com", "dashboard")
print(url)    # https://example.com/dashboard

# ── DEFAULT PARAMETERS ───────────────────────────────────────────
# If argument is not passed, the default is used

def login(username, password, remember=False):
    print(f"Username : {username}")
    print(f"Password : {password}")
    print(f"Remember : {remember}")
    print("---")

login("admin", "pass123")
# Username : admin
# Password : pass123
# Remember : False

login("admin", "pass123", remember=True)
# Username : admin
# Password : pass123
# Remember : True

# ── KEYWORD ARGUMENTS ────────────────────────────────────────────
# Pass arguments by name — order doesn't matter

def launch_browser(browser, headless, timeout):
    print(f"Browser: {browser}, Headless: {headless}, Timeout: {timeout}ms")

launch_browser(timeout=30000, browser="chromium", headless=True)
# Browser: chromium, Headless: True, Timeout: 30000ms

# ── MULTIPLE RETURN VALUES ────────────────────────────────────────
def get_page_info(title, status_code):
    passed  = status_code == 200
    message = "OK" if passed else "Error"
    return title, status_code, passed, message

title, code, ok, msg = get_page_info("Login Page", 200)
print(f"Title: {title} | Code: {code} | Pass: {ok} | Msg: {msg}")
# Title: Login Page | Code: 200 | Pass: True | Msg: OK

# ── RETURNING None (implicitly) ───────────────────────────────────
def click(selector):
    print(f"Clicked: {selector}")
    # no return → returns None

result = click("#login-btn")
print(result)    # None

# ── DOCSTRING — document your function ──────────────────────────
def fill_field(selector, value):
    """
    Fill an input field.

    Args:
        selector (str): CSS selector of the input element.
        value    (str): Text to type into the field.
    """
    print(f"Filled '{selector}' with '{value}'")

help(fill_field)   # prints the docstring

fill_field("#username", "admin")
# Filled '#username' with 'admin'

# ── FUNCTION CALLING ANOTHER FUNCTION ────────────────────────────
def open_browser(url):
    print(f"Opening browser at: {url}")

def fill_login_form(username, password):
    fill_field("#username", username)
    fill_field("#password", password)

def click_submit():
    click("#submit-btn")

def do_login(url, username, password):
    """Full login flow composed of smaller functions."""
    open_browser(url)
    fill_login_form(username, password)
    click_submit()
    print("Login flow completed.")

do_login("https://example.com/login", "admin", "pass123")
# Opening browser at: https://example.com/login
# Filled '#username' with 'admin'
# Filled '#password' with 'pass123'
# Clicked: #submit-btn
# Login flow completed.

# ── FUNCTION WITH VALIDATION ──────────────────────────────────────
def build_url(base, path):
    if not base.startswith("http"):
        raise ValueError(f"Invalid base URL: {base}")
    if not path:
        raise ValueError("Path cannot be empty")
    return f"{base.rstrip('/')}/{path.lstrip('/')}"

print(build_url("https://example.com", "/dashboard"))
# https://example.com/dashboard

print(build_url("https://example.com/", "profile"))
# https://example.com/profile

try:
    build_url("ftp://bad", "page")
except ValueError as e:
    print(f"Error: {e}")
# Error: Invalid base URL: ftp://bad

# ── FUNCTION AS ARGUMENT (Higher-order function) ──────────────────
def run_step(step_name, action_fn, *args):
    print(f"[STEP] {step_name}")
    action_fn(*args)
    print(f"[DONE] {step_name}\n")

run_step("Open Login Page", navigate, "https://example.com/login")
run_step("Fill Username",   fill_field, "#username", "admin")
run_step("Click Submit",    click, "#submit-btn")
# [STEP] Open Login Page
# Navigating to: https://example.com/login
# [DONE] Open Login Page
#
# [STEP] Fill Username
# Filled '#username' with 'admin'
# [DONE] Fill Username
#
# [STEP] Click Submit
# Clicked: #submit-btn
# [DONE] Click Submit

# ── QUESTIONS ────────────────────────────────────────────────────
"""
 Q1. What is the difference between a parameter and an argument?
     Parameter = variable in function definition  → def fn(x)
     Argument  = actual value passed when calling → fn(10)

 Q2. What does a function return if there is no return statement?
     Expected: None

 Q3. What is a default argument? Can you put it BEFORE a normal argument?
     Expected: No — defaults must come AFTER non-default arguments
     def fn(a=1, b):  → SyntaxError
     def fn(b, a=1):  → OK

 Q4. What is the output of:
     def double(n):
         return n * 2
     print(double(double(3)))
     Expected: 12   (double(3)=6, double(6)=12)

 Q5. Write a function get_element_text(selector) that returns a
     simulated element text based on the selector:
     "#title"   → "Welcome Admin"
     "#message" → "Login Successful"
     others     → "Unknown"
"""
