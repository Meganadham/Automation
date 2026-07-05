# ================================================================
#  CONCEPT 01 — VARIABLES & DATA TYPES
#  Why in UI Automation: store URLs, selectors, timeouts, flags
# ================================================================

# ── WHAT IS A VARIABLE? ──────────────────────────────────────────
# A variable is a named container that holds a value.
# Python automatically detects the type — no need to declare it.

# ── THE 4 BASIC DATA TYPES ───────────────────────────────────────

#  1. str  → text / string
url      = "https://example.com"
selector = "#login-btn"
username = "admin"

#  2. int  → whole numbers
timeout  = 30
port     = 8080
retry    = 3

#  3. float → decimal numbers
load_time = 2.5
version   = 3.11

#  4. bool → True or False only
is_visible  = True
is_headless = False
logged_in   = False

# ── PRINT & CHECK TYPE ───────────────────────────────────────────
print(url)              # https://example.com
print(timeout)          # 30
print(load_time)        # 2.5
print(is_visible)       # True

print(type(url))        # <class 'str'>
print(type(timeout))    # <class 'int'>
print(type(load_time))  # <class 'float'>
print(type(is_visible)) # <class 'bool'>

# ── NAMING RULES ─────────────────────────────────────────────────
# VALID names:
user_name   = "Alice"    # snake_case  ← Python convention
userName    = "Alice"    # camelCase   (valid, but less Pythonic)
_private    = "hidden"   # starts with underscore
BASE_URL    = "https://example.com"  # UPPER_CASE → constant (convention)

# INVALID names:
# 2name = "bad"     → starts with number — SyntaxError
# my-name = "bad"   → hyphen not allowed  — SyntaxError
# class = "bad"     → reserved keyword    — SyntaxError

# ── MULTIPLE ASSIGNMENT ──────────────────────────────────────────
a = b = c = 0              # all three get 0
print(a, b, c)             # 0 0 0

x, y, z = 10, 20, 30      # unpack / multiple assignment
print(x, y, z)             # 10 20 30

# ── TYPE CONVERSION ──────────────────────────────────────────────
# Often needed when reading from files, input, JSON

num_str = "25"
num_int = int(num_str)         # str → int
print(num_int + 5)             # 30

pi_str  = "3.14"
pi_float = float(pi_str)       # str → float
print(pi_float * 2)            # 6.28

number   = 100
as_str   = str(number)         # int → str
print("Value: " + as_str)      # Value: 100

flag     = 1
as_bool  = bool(flag)          # int → bool  (0 = False, anything else = True)
print(as_bool)                 # True
print(bool(0))                 # False

# ── CHECKING TYPE WITH isinstance() ─────────────────────────────
print(isinstance(url, str))           # True (checks whether a variable is of a given type — returns True or False)
print(isinstance(timeout, int))       # True
print(isinstance(is_visible, bool))   # True
print(isinstance(load_time, float))   # True

# ── NONE — absence of value ──────────────────────────────────────
# Used when a value is not yet set or not returned

result = None
print(result)            # None
print(type(result))      # <class 'NoneType'>
print(result is None)    # True  ← correct way to check for None

# ── REAL AUTOMATION USAGE EXAMPLE ───────────────────────────────
browser      = "chromium"    # str
headless     = False         # bool
timeout_ms   = 30000         # int  (milliseconds)
base_url     = "https://myapp.com"  # str
max_retries  = 3             # int

print(f"Browser : {browser}")
print(f"Headless: {headless}")
print(f"Timeout : {timeout_ms}ms")
print(f"Base URL: {base_url}")
print(f"Retries : {max_retries}")

# Expected Output:
# Browser : chromium
# Headless: False
# Timeout : 30000ms
# Base URL: https://myapp.com
# Retries : 3

# ── QUESTIONS ────────────────────────────────────────────────────
"""
 Q1. What are the 4 basic data types in Python?
 Q2. What is the output of: print(type(True))?
 Q3. What is the difference between int(3.9) and round(3.9)?
 Q4. What does bool(0) return? What about bool("")?
 Q5. Declare variables: page_title (str), load_time (float),
     is_logged_in (bool), retry_count (int) and print each with its type.
"""
