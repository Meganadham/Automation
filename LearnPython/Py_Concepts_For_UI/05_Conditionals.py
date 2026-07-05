# ================================================================
#  CONCEPT 05 — CONDITIONALS (if / elif / else)
#  Why in UI Automation: validate results, branch test logic
# ================================================================

# ── BASIC if / elif / else ───────────────────────────────────────
status_code = 200

if status_code == 200:
    print("Page loaded successfully")    # ← this runs
elif status_code == 404:
    print("Page not found")
elif status_code == 500:
    print("Server error")
else:
    print("Unexpected status:", status_code)

# Expected Output:
# Page loaded successfully

# ── COMPARISON OPERATORS ─────────────────────────────────────────
# ==   equal to
# !=   not equal to
# >    greater than
# <    less than
# >=   greater than or equal to
# <=   less than or equal to

a = 10
print(a == 10)   # True
print(a != 5)    # True
print(a > 8)     # True
print(a < 8)     # False
print(a >= 10)   # True
print(a <= 9)    # False

# ── LOGICAL OPERATORS ────────────────────────────────────────────
# and → both conditions must be True
# or  → at least one condition must be True
# not → reverses the condition

is_logged_in  = True
is_admin      = False
page_visible  = True

if is_logged_in and page_visible:
    print("User can see the page")       # ← runs

if is_admin or is_logged_in:
    print("Access granted")              # ← runs

if not is_admin:
    print("User is NOT an admin")        # ← runs

# ── CHAINING CONDITIONS ───────────────────────────────────────────
score = 75

if score >= 90:
    grade = "A"
elif score >= 75:
    grade = "B"                          # ← this branch
elif score >= 60:
    grade = "C"
else:
    grade = "F"

print(f"Score: {score} → Grade: {grade}")
# Score: 75 → Grade: B

# ── TERNARY (ONE-LINE if-else) ────────────────────────────────────
# Syntax: value_if_true  if  condition  else  value_if_false

status = "PASS" if score >= 60 else "FAIL"
print(status)       # PASS

message = "Admin user" if is_admin else "Regular user"
print(message)      # Regular user

# ── CHECKING None ─────────────────────────────────────────────────
element = None

if element is None:
    print("Element not found on page")   # ← runs

# Common mistake:
# if element == None:  ← works but not Pythonic
# Correct way:
# if element is None   ← always use 'is' for None

# ── TRUTHY / FALSY VALUES ─────────────────────────────────────────
# Python treats these as False:
# False, None, 0, 0.0, "", [], {}, ()
# Everything else is True

def check(val):
    if val:
        print(f"{val!r:15} → Truthy")
    else:
        print(f"{val!r:15} → Falsy")

check("")            #  ''              → Falsy
check("hello")       # 'hello'          → Truthy
check(0)             #  0               → Falsy
check(42)            #  42              → Truthy
check([])            #  []              → Falsy
check(["a"])         #  ['a']           → Truthy
check(None)          #  None            → Falsy
check(False)         #  False           → Falsy

# ── MEMBERSHIP: in / not in ───────────────────────────────────────
browsers = ["chromium", "firefox", "webkit"]

if "chromium" in browsers:
    print("Browser supported")       # ← runs

if "edge" not in browsers:
    print("Edge not in the list")    # ← runs

url = "https://example.com/login"
if "login" in url:
    print("This is a login page")    # ← runs

# ── NESTED if ────────────────────────────────────────────────────
role    = "admin"
active  = True

if role == "admin":
    if active:
        print("Admin is active — full access")   # ← runs
    else:
        print("Admin is inactive — no access")
else:
    print("Regular user")

# ── PRACTICAL AUTOMATION EXAMPLE ─────────────────────────────────
def verify_login(page_title, error_text=None):
    if error_text:
        print(f"FAIL — Error shown: {error_text}")
    elif "Dashboard" in page_title:
        print("PASS — Login successful, Dashboard loaded")
    elif "Login" in page_title:
        print("FAIL — Still on login page")
    else:
        print(f"UNKNOWN — Unexpected page: {page_title}")

verify_login("Dashboard | MyApp")
# PASS — Login successful, Dashboard loaded

verify_login("Login | MyApp")
# FAIL — Still on login page

verify_login("Login | MyApp", error_text="Invalid credentials")
# FAIL — Error shown: Invalid credentials

verify_login("404 Not Found")
# UNKNOWN — Unexpected page: 404 Not Found

# ── QUESTIONS ────────────────────────────────────────────────────
"""
 Q1. What is the output of:
     x = 0
     print("yes") if x else print("no")
     Expected: no  (0 is Falsy)

 Q2. What is the difference between == and is?
     ==  compares VALUES
     is  compares IDENTITY (same object in memory)
     None check: always use  value is None

 Q3. What is the output of:
     lst = [1, 2, 3]
     if lst:
         print("Not empty")
     Expected: Not empty  (non-empty list is Truthy)

 Q4. Write a ternary that sets result = "Even" if num is even, else "Odd"
     Expected: result = "Even" if num % 2 == 0 else "Odd"

 Q5. What does 'not in' do? Give an automation example.
     Expected: checks item is absent from a list/string
     e.g.  if "error" not in page_text: print("No error")
"""
