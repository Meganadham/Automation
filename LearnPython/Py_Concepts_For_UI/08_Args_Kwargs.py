# ================================================================
#  CONCEPT 08 — *args & **kwargs
#  Why in UI Automation: flexible helper functions, config passing
# ================================================================

# ── PROBLEM WITHOUT *args ─────────────────────────────────────────
# You don't always know how many arguments will be passed

# BAD — fixed number of params:
def fill_two_fields(f1, f2):
    print(f"Filling: {f1}, {f2}")

# What if you need to fill 3, 4, or 5 fields? → rewrite every time
# SOLUTION → *args

# ── *args — variable positional arguments ────────────────────────
# Collects all extra positional arguments into a TUPLE

def fill_fields(*fields):
    print(f"Type of 'fields': {type(fields)}")   # <class 'tuple'>
    for field in fields:
        print(f"  Filling: {field}")
    print()

fill_fields("#username")
# Type of 'fields': <class 'tuple'>
#   Filling: #username

fill_fields("#username", "#password")
# Type of 'fields': <class 'tuple'>
#   Filling: #username
#   Filling: #password

fill_fields("#username", "#password", "#confirm", "#email")
# Type of 'fields': <class 'tuple'>
#   Filling: #username
#   Filling: #password
#   Filling: #confirm
#   Filling: #email

# ── Mixing regular + *args ────────────────────────────────────────
# Regular params MUST come before *args

def run_test(test_name, *steps):
    print(f"Running: {test_name}")
    for i, step in enumerate(steps, 1):
        print(f"  Step {i}: {step}")
    print()

run_test("Login Test", "Open browser", "Fill credentials", "Click submit", "Verify dashboard")
# Running: Login Test
#   Step 1: Open browser
#   Step 2: Fill credentials
#   Step 3: Click submit
#   Step 4: Verify dashboard

# ── **kwargs — variable keyword arguments ────────────────────────
# Collects all extra keyword arguments into a DICTIONARY

def configure(**options):
    print(f"Type of 'options': {type(options)}")   # <class 'dict'>
    for key, value in options.items():
        print(f"  {key}: {value}")
    print()

configure(browser="chromium")
# Type of 'options': <class 'dict'>
#   browser: chromium

configure(browser="firefox", headless=True, timeout=30000)
# Type of 'options': <class 'dict'>
#   browser: firefox
#   headless: True
#   timeout: 30000

configure(browser="webkit", headless=False, timeout=10000, video=True, screenshot=True)
# Type of 'options': <class 'dict'>
#   browser: webkit
#   headless: False
#   timeout: 10000
#   video: True
#   screenshot: True

# ── Mixing regular + **kwargs ─────────────────────────────────────
def launch(browser, **settings):
    print(f"Browser: {browser}")
    for k, v in settings.items():
        print(f"  {k} = {v}")
    print()

launch("chromium", headless=True, slow_mo=500, timeout=30000)
# Browser: chromium
#   headless = True
#   slow_mo = 500
#   timeout = 30000

# ── Using ALL three together: regular, *args, **kwargs ────────────
def report(title, *tags, **meta):
    print(f"Title : {title}")
    print(f"Tags  : {tags}")
    print(f"Meta  : {meta}")
    print()

report("Login Test", "smoke", "regression", status="PASS", duration=1.23)
# Title : Login Test
# Tags  : ('smoke', 'regression')
# Meta  : {'status': 'PASS', 'duration': 1.23}

# ── UNPACKING with * and ** ───────────────────────────────────────
# Pass a list as positional args using *
# Pass a dict as keyword args using **

def login(url, username, password):
    print(f"URL     : {url}")
    print(f"Username: {username}")
    print(f"Password: {password}")
    print()

args_list = ["https://example.com/login", "admin", "pass123"]
login(*args_list)           # unpacks list into positional args
# URL     : https://example.com/login
# Username: admin
# Password: pass123

args_dict = {"url": "https://example.com", "username": "user1", "password": "abc"}
login(**args_dict)          # unpacks dict into keyword args
# URL     : https://example.com
# Username: user1
# Password: abc

# ── PRACTICAL AUTOMATION EXAMPLE ─────────────────────────────────
def assert_page(**checks):
    """
    Generic assertion checker.
    Pass any number of named checks with True/False results.
    """
    results = []
    for check_name, passed in checks.items():
        symbol = "PASS" if passed else "FAIL"
        print(f"  [{symbol}] {check_name}")
        results.append(passed)
    overall = "ALL PASSED" if all(results) else "SOME FAILED"
    print(f"  Overall: {overall}\n")

assert_page(
    title_visible    = True,
    nav_menu_present = True,
    logout_button    = True,
    error_banner     = False,    # no error = PASS means this is wrong usage
)
#   [PASS] title_visible
#   [PASS] nav_menu_present
#   [PASS] logout_button
#   [FAIL] error_banner
#   Overall: SOME FAILED

# ── QUESTIONS ────────────────────────────────────────────────────
"""
 Q1. What type does *args give you inside the function?
     Expected: tuple

 Q2. What type does **kwargs give you inside the function?
     Expected: dict

 Q3. What is the output of:
     def show(*args):
         print(args)
     show(1, 2, 3)
     Expected: (1, 2, 3)

 Q4. What is the output of:
     def show(**kwargs):
         print(kwargs)
     show(a=1, b=2)
     Expected: {'a': 1, 'b': 2}

 Q5. What does * do when CALLING a function (not defining)?
     Expected: unpacks a list/tuple into positional arguments
     e.g.  fn(*[1, 2, 3])  is same as  fn(1, 2, 3)
"""
