# ================================================================
#  CONCEPT 10 — EXCEPTION HANDLING (try / except / finally)
#  Why in UI Automation: handle timeouts, missing elements, failures
# ================================================================

# ── WHY HANDLE EXCEPTIONS? ───────────────────────────────────────
# Without handling: one error crashes the entire test run
# With handling:    capture the failure, log it, continue or retry

# ── BASIC try / except ────────────────────────────────────────────
print("--- Basic try/except ---")
try:
    result = 10 / 0         # ZeroDivisionError
    print(result)
except ZeroDivisionError:
    print("Cannot divide by zero!")

print("Script continues after the error")
# Cannot divide by zero!
# Script continues after the error

# ── CATCHING THE ERROR MESSAGE ────────────────────────────────────
print("\n--- Catching error message ---")
try:
    num = int("abc")        # ValueError: invalid literal for int()
except ValueError as e:
    print(f"ValueError caught: {e}")
# ValueError caught: invalid literal for int() with base 10: 'abc'

# ── MULTIPLE except BLOCKS ────────────────────────────────────────
print("\n--- Multiple except ---")
def parse_number(text):
    try:
        return int(text)
    except ValueError:
        print(f"  '{text}' is not a valid integer")
        return None
    except TypeError:
        print(f"  Expected a string, got {type(text).__name__}")
        return None

print(parse_number("42"))      # 42
print(parse_number("hello"))   #   'hello' is not a valid integer → None
print(parse_number(None))      #   Expected a string, got NoneType → None

# ── except with multiple error types ─────────────────────────────
def safe_index(lst, index):
    try:
        return lst[index]
    except (IndexError, TypeError) as e:
        print(f"Access error: {e}")
        return None

items = [10, 20, 30]
print(safe_index(items, 1))    # 20
print(safe_index(items, 5))    # Access error: list index out of range → None
print(safe_index(None, 1))     # Access error: 'NoneType' not subscriptable → None

# ── else — runs if NO exception occurred ─────────────────────────
print("\n--- try / except / else ---")
try:
    value = int("100")
except ValueError:
    print("Failed to parse")
else:
    print(f"Parsed successfully: {value}")
# Parsed successfully: 100

# ── finally — ALWAYS runs (cleanup) ──────────────────────────────
print("\n--- finally ---")
def open_file(path):
    f = None
    try:
        f = open(path, "r")
        content = f.read()
        print(f"Read {len(content)} characters")
    except FileNotFoundError:
        print(f"File not found: {path}")
    finally:
        if f:
            f.close()
            print("File closed.")   # runs even if exception occurred

open_file("test_log.txt")    # created in concept 11, may or may not exist
# File not found: test_log.txt   (if doesn't exist)
# File closed.                   → always printed

# ── RAISING EXCEPTIONS ────────────────────────────────────────────
print("\n--- raise ---")
def validate_url(url):
    if not isinstance(url, str):
        raise TypeError(f"URL must be a string, got {type(url).__name__}")
    if not url.startswith("http"):
        raise ValueError(f"URL must start with http/https: {url}")
    return True

try:
    validate_url(123)
except TypeError as e:
    print(f"TypeError: {e}")
# TypeError: URL must be a string, got int

try:
    validate_url("ftp://badurl.com")
except ValueError as e:
    print(f"ValueError: {e}")
# ValueError: URL must start with http/https: ftp://badurl.com

validate_url("https://example.com")   # no exception → continues

# ── CUSTOM EXCEPTION CLASSES ─────────────────────────────────────
print("\n--- Custom exceptions ---")

class ElementNotFoundError(Exception):
    """Raised when a page element cannot be located."""
    pass

class LoginFailedError(Exception):
    """Raised when login authentication fails."""
    def __init__(self, username, reason):
        super().__init__(f"Login failed for '{username}': {reason}")
        self.username = username
        self.reason   = reason

def find_element(selector):
    # Simulate element not found
    if selector == "#missing":
        raise ElementNotFoundError(f"Element not found: {selector}")
    return f"<Element {selector}>"

def login(username, password):
    if not username:
        raise LoginFailedError(username, "username is empty")
    if password != "correct":
        raise LoginFailedError(username, "incorrect password")
    return True

# Test custom exceptions
try:
    find_element("#missing")
except ElementNotFoundError as e:
    print(f"ElementNotFoundError: {e}")
# ElementNotFoundError: Element not found: #missing

try:
    login("admin", "wrongpass")
except LoginFailedError as e:
    print(f"LoginFailedError: {e}")
    print(f"  Username: {e.username}")
    print(f"  Reason  : {e.reason}")
# LoginFailedError: Login failed for 'admin': incorrect password
#   Username: admin
#   Reason  : incorrect password

# ── RETRY PATTERN — common in automation ──────────────────────────
print("\n--- Retry pattern ---")
import time

def retry(action_fn, retries=3, delay=0):
    """Retry action_fn up to 'retries' times if it raises an exception."""
    last_error = None
    for attempt in range(1, retries + 1):
        try:
            result = action_fn()
            print(f"  Succeeded on attempt {attempt}")
            return result
        except Exception as e:
            last_error = e
            print(f"  Attempt {attempt} failed: {e}")
            if delay:
                time.sleep(delay)
    raise last_error   # re-raise the last error after all retries

attempt_count = 0

def flaky_action():
    global attempt_count
    attempt_count += 1
    if attempt_count < 3:
        raise ConnectionError("Network timeout")
    return "Success!"

try:
    result = retry(flaky_action, retries=5)
    print(f"Result: {result}")
except Exception as e:
    print(f"All retries failed: {e}")
# Attempt 1 failed: Network timeout
# Attempt 2 failed: Network timeout
# Succeeded on attempt 3
# Result: Success!

# ── SAFE WRAPPER PATTERN ──────────────────────────────────────────
print("\n--- Safe wrapper ---")
def safe_get_text(selector, default=""):
    try:
        # Simulate: would be page.text_content(selector)
        if selector == "#broken":
            raise RuntimeError("Element detached from DOM")
        return f"Text from {selector}"
    except Exception as e:
        print(f"  Warning: could not get text for '{selector}': {e}")
        return default

print(safe_get_text("#title"))      # Text from #title
print(safe_get_text("#broken"))
# Warning: could not get text for '#broken': Element detached from DOM
print(safe_get_text("#broken", default="N/A"))  # N/A

# ── QUESTIONS ────────────────────────────────────────────────────
"""
 Q1. What is the difference between except, else, and finally?
     except  → runs when an exception OCCURS
     else    → runs only when NO exception occurs
     finally → ALWAYS runs (cleanup)

 Q2. What does 'raise' do?
     Expected: manually triggers an exception

 Q3. What is the output of:
     try:
         print(1/0)
     except ZeroDivisionError:
         print("caught")
     finally:
         print("done")
     Expected:
     caught
     done

 Q4. When would you create a custom exception class?
     Expected: when built-in exceptions are too generic
     e.g.  ElementNotFoundError, LoginFailedError

 Q5. What is wrong with this code?
     try:
         risky()
     except:
         pass
     Expected: bare except catches EVERYTHING including KeyboardInterrupt,
     SystemExit. Always catch specific exceptions.
"""
