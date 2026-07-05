# ================================================================
#  CONCEPT 16 — Scope (Local, Global, Enclosing, Built-in)
#  Why in UI Automation: constants (BASE_URL), config variables,
#                        shared state, closures in fixtures
# ================================================================

# ─────────────────────────────────────────
# PART 1: LOCAL SCOPE
# ─────────────────────────────────────────
# Variables created INSIDE a function exist only there.
# They are destroyed when the function ends.

def get_url():
    path = "/login"          # local variable — only exists here
    url  = "https://example.com" + path
    return url

print(get_url())             # Expected: https://example.com/login

# print(path)                # ← ERROR: NameError: name 'path' is not defined
# print(url)                 # ← ERROR: same — local scope only

# ─────────────────────────────────────────
# PART 2: GLOBAL SCOPE
# ─────────────────────────────────────────
# Variables at the TOP of the file are global.
# All functions can READ them.

BASE_URL   = "https://example.com"   # global constant (UPPER_CASE convention)
TIMEOUT    = 30
BROWSER    = "chromium"

def build_url(path):
    return f"{BASE_URL}/{path}"     # reading global — OK

def show_config():
    print(f"Browser : {BROWSER}")
    print(f"Timeout : {TIMEOUT}s")
    print(f"Base URL: {BASE_URL}")

print(build_url("login"))           # Expected: https://example.com/login
print(build_url("dashboard"))       # Expected: https://example.com/dashboard
show_config()
# Expected:
# Browser : chromium
# Timeout : 30s
# Base URL: https://example.com

# ─────────────────────────────────────────
# PART 3: MODIFYING A GLOBAL INSIDE A FUNCTION
# ─────────────────────────────────────────
# To CHANGE a global variable inside a function, use `global` keyword.

test_count = 0    # global counter

def run_test(name):
    global test_count          # declare we want to modify the global
    test_count += 1
    print(f"Running test #{test_count}: {name}")

run_test("Login Test")
run_test("Logout Test")
run_test("Search Test")
print("Total tests run:", test_count)
# Expected:
# Running test #1: Login Test
# Running test #2: Logout Test
# Running test #3: Search Test
# Total tests run: 3

# Without `global`, a new local variable is created instead:
counter = 100

def bad_increment():
    counter = counter + 1    # ← UnboundLocalError at runtime!
    # Python sees assignment → treats `counter` as local
    # but it's read before assignment → error

# bad_increment()   # Uncomment to see: UnboundLocalError

# ─────────────────────────────────────────
# PART 4: SAME NAME — LOCAL SHADOWS GLOBAL
# ─────────────────────────────────────────
# If a local variable has the same name as a global,
# the local one is used inside the function (shadows global).

browser = "chromium"   # global

def launch():
    browser = "firefox"           # local — does NOT change global
    print("Inside:", browser)     # uses local

launch()
print("Outside:", browser)
# Expected:
# Inside:  firefox
# Outside: chromium     ← global unchanged

# ─────────────────────────────────────────
# PART 5: ENCLOSING SCOPE (Nested Functions)
# ─────────────────────────────────────────
# A function inside a function can READ the outer function's variables.

def outer():
    base = "https://example.com"     # enclosing scope variable

    def inner(path):
        # `base` comes from enclosing scope (outer function)
        return f"{base}/{path}"

    print(inner("login"))
    print(inner("home"))

outer()
# Expected:
# https://example.com/login
# https://example.com/home

# ─────────────────────────────────────────
# PART 6: nonlocal — Modify Enclosing Variable
# ─────────────────────────────────────────

def make_counter():
    count = 0                # enclosing variable

    def increment():
        nonlocal count       # modify the enclosing variable
        count += 1
        print(f"Count: {count}")

    return increment

counter_fn = make_counter()
counter_fn()    # Expected: Count: 1
counter_fn()    # Expected: Count: 2
counter_fn()    # Expected: Count: 3

# ─────────────────────────────────────────
# PART 7: CLOSURES
# ─────────────────────────────────────────
# A closure is when an inner function "remembers" the outer
# function's variable even after the outer function has finished.
# Used in automation for factory functions (e.g., URL builders).

def url_builder(base_url):
    def build(path):
        return f"{base_url}/{path}"
    return build       # returns inner function — closure

# Create URL builders for different environments
prod_url  = url_builder("https://prod.example.com")
stage_url = url_builder("https://staging.example.com")

print(prod_url("login"))      # Expected: https://prod.example.com/login
print(prod_url("dashboard"))  # Expected: https://prod.example.com/dashboard
print(stage_url("login"))     # Expected: https://staging.example.com/login

# Both closures remember their own `base_url` independently.

# ─────────────────────────────────────────
# PART 8: LEGB RULE (Python variable lookup order)
# ─────────────────────────────────────────
"""
Python looks up variables in this order:

  L — Local        : inside the current function
  E — Enclosing    : in any outer (enclosing) function
  G — Global       : at the module (file) level
  B — Built-in     : Python built-ins (print, len, type, etc.)

If not found in any scope → NameError
"""

x = "global x"

def outer_fn():
    x = "enclosing x"

    def inner_fn():
        # x = "local x"   # uncomment to use local
        print(x)           # Finds "enclosing x" first (E before G)

    inner_fn()

outer_fn()         # Expected: enclosing x
print(x)           # Expected: global x  (unchanged)

# ─────────────────────────────────────────
# PART 9: AUTOMATION BEST PRACTICE — Config as Global Constants
# ─────────────────────────────────────────

# conftest.py or config.py pattern (simulated here)
BASE_URL    = "https://example.com"
HEADLESS    = True
SLOW_MO     = 0
DEFAULT_TIMEOUT = 30_000   # milliseconds

def get_launch_options():
    return {
        "headless": HEADLESS,
        "slow_mo":  SLOW_MO,
    }

def get_context_options():
    return {
        "base_url": BASE_URL,
    }

print(get_launch_options())
# Expected: {'headless': True, 'slow_mo': 0}

print(get_context_options())
# Expected: {'base_url': 'https://example.com'}

# ─────────────────────────────────────────
# QUESTIONS
# ─────────────────────────────────────────
"""
 Q1. What are the 4 scopes in the LEGB rule?
 Q2. Can a function read a global variable without the global keyword?
 Q3. Can a function MODIFY a global variable without the global keyword?
 Q4. What is variable shadowing? Give an example.
 Q5. What is the difference between global and nonlocal?
 Q6. What is a closure? When is it useful?
 Q7. What happens if you try to use a variable before assigning it?
 Q8. Why should you use UPPER_CASE for global constants?
 Q9. What is the built-in scope? Give 3 examples of built-in names.
Q10. Create a closure factory that builds selectors: e.g., css_selector("btn") → "#btn"
"""
