# ================================================================
#  CONCEPT 15 — Decorators
#  Why in UI Automation: @pytest.fixture, @pytest.mark.parametrize,
#                        logging wrappers, retry logic, timing
# ================================================================

import time
import functools

# ─────────────────────────────────────────
# PART 1: WHAT IS A DECORATOR?
# ─────────────────────────────────────────
# A decorator is a function that WRAPS another function
# to add extra behaviour — before or after it runs.
# Syntax: @decorator_name placed above a function definition.

# Step-by-step: WITHOUT decorator syntax first
def my_decorator(func):
    def wrapper():
        print("--- Before function ---")
        func()
        print("--- After function ---")
    return wrapper

def say_hello():
    print("Hello!")

# Manually wrapping
say_hello = my_decorator(say_hello)
say_hello()
# Expected:
# --- Before function ---
# Hello!
# --- After function ---

# ─────────────────────────────────────────
# PART 2: USING @ SYNTAX (same thing, cleaner)
# ─────────────────────────────────────────

def simple_decorator(func):
    def wrapper():
        print("Before")
        func()
        print("After")
    return wrapper

@simple_decorator
def greet():
    print("Good morning!")

greet()
# Expected:
# Before
# Good morning!
# After

# ─────────────────────────────────────────
# PART 3: DECORATOR WITH ARGUMENTS (*args, **kwargs)
# ─────────────────────────────────────────
# Real automation functions have arguments — use *args/**kwargs
# to pass them through the wrapper.

def log_step(func):
    @functools.wraps(func)    # preserves original function name & docstring
    def wrapper(*args, **kwargs):
        print(f"[LOG] Running: {func.__name__}  args={args}  kwargs={kwargs}")
        result = func(*args, **kwargs)
        print(f"[LOG] Done:    {func.__name__}")
        return result
    return wrapper

@log_step
def click_button(selector):
    print(f"  Clicked: {selector}")

@log_step
def fill_field(selector, value):
    print(f"  Filled '{selector}' with '{value}'")

@log_step
def navigate(url, timeout=30):
    print(f"  Navigating to {url} (timeout={timeout}s)")

click_button("#login-btn")
# Expected:
# [LOG] Running: click_button  args=('#login-btn',)  kwargs={}
#   Clicked: #login-btn
# [LOG] Done:    click_button

fill_field("#username", "admin")
# Expected:
# [LOG] Running: fill_field  args=('#username', 'admin')  kwargs={}
#   Filled '#username' with 'admin'
# [LOG] Done:    fill_field

navigate("https://example.com", timeout=60)
# Expected:
# [LOG] Running: navigate  args=('https://example.com',)  kwargs={'timeout': 60}
#   Navigating to https://example.com (timeout=60s)
# [LOG] Done:    navigate

# ─────────────────────────────────────────
# PART 4: TIMING DECORATOR
# ─────────────────────────────────────────
# Measure how long a test step takes

def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start  = time.time()
        result = func(*args, **kwargs)
        end    = time.time()
        print(f"[TIMER] {func.__name__} took {end - start:.4f}s")
        return result
    return wrapper

@timer
def load_page(url):
    time.sleep(0.05)   # simulate page load
    print(f"  Page loaded: {url}")

load_page("https://example.com/dashboard")
# Expected:
#   Page loaded: https://example.com/dashboard
# [TIMER] load_page took 0.05xxs

# ─────────────────────────────────────────
# PART 5: RETRY DECORATOR
# ─────────────────────────────────────────
# Retry a flaky step up to N times before failing

def retry(max_attempts=3, delay=0.1):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    print(f"[RETRY] Attempt {attempt}/{max_attempts} failed: {e}")
                    if attempt == max_attempts:
                        raise
                    time.sleep(delay)
        return wrapper
    return decorator

attempt_count = 0   # simulates a flaky element

@retry(max_attempts=3, delay=0.05)
def click_flaky_element(selector):
    global attempt_count
    attempt_count += 1
    if attempt_count < 3:
        raise TimeoutError(f"Element '{selector}' not found")
    print(f"  Successfully clicked: {selector}")

click_flaky_element("#popup-close-btn")
# Expected:
# [RETRY] Attempt 1/3 failed: Element '#popup-close-btn' not found
# [RETRY] Attempt 2/3 failed: Element '#popup-close-btn' not found
#   Successfully clicked: #popup-close-btn

# ─────────────────────────────────────────
# PART 6: STACKING MULTIPLE DECORATORS
# ─────────────────────────────────────────
# You can stack decorators — they apply bottom-up

@timer
@log_step
def submit_form(form_id):
    time.sleep(0.02)
    print(f"  Form '{form_id}' submitted")

submit_form("checkout-form")
# Expected (log_step wraps inner, timer wraps outer):
# [LOG] Running: submit_form  args=('checkout-form',)  kwargs={}
#   Form 'checkout-form' submitted
# [LOG] Done:    submit_form
# [TIMER] submit_form took 0.02xxs

# ─────────────────────────────────────────
# PART 7: PYTEST-STYLE DECORATORS (How they work)
# ─────────────────────────────────────────
# These are the decorators you will use in actual automation:

PYTEST_EXAMPLES = '''
import pytest

# @pytest.fixture — marks a function as setup/teardown provider
@pytest.fixture
def browser():
    print("Setup: launch browser")
    yield "browser_object"
    print("Teardown: close browser")

# @pytest.mark.parametrize — run test with multiple inputs
@pytest.mark.parametrize("username, password, expected", [
    ("admin",  "pass123", "Dashboard"),
    ("user1",  "wrong",   "Invalid credentials"),
])
def test_login(browser, username, password, expected):
    # browser is injected by the fixture above
    assert expected in page_content

# @pytest.mark.skip — skip a test
@pytest.mark.skip(reason="Feature not implemented yet")
def test_payment():
    pass

# @pytest.mark.xfail — mark expected failure
@pytest.mark.xfail
def test_known_bug():
    assert 1 == 2
'''

print("\n--- Pytest decorator examples (read above as string) ---")
print(PYTEST_EXAMPLES)

# ─────────────────────────────────────────
# QUESTIONS
# ─────────────────────────────────────────
"""
 Q1. What is a decorator and what problem does it solve?
 Q2. Why do we use @functools.wraps(func) inside a decorator?
 Q3. Why do wrapper functions use *args and **kwargs?
 Q4. What is the difference between @decorator and @decorator()?
 Q5. How do you stack two decorators on a single function?
 Q6. Write a decorator that prints "TEST STARTED" and "TEST ENDED".
 Q7. What does @pytest.fixture do?
 Q8. What does @pytest.mark.parametrize do?
 Q9. Write a retry decorator that retries a function 2 times.
Q10. What is the execution order when two decorators are stacked?
"""
