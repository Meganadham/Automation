# ================================================================
#  CONCEPT 14 — Lambda, Map, Filter
#  Why in UI Automation: sort test data, transform lists,
#                        filter results, key-based sorting
# ================================================================

# ─────────────────────────────────────────
# PART 1: LAMBDA (Anonymous Function)
# ─────────────────────────────────────────
# A lambda is a one-line function with no name.
# Syntax: lambda arguments: expression

# Regular function
def square(x):
    return x ** 2

# Same as lambda
square_lambda = lambda x: x ** 2

print(square(5))         # Expected: 25
print(square_lambda(5))  # Expected: 25

# Lambda with 2 arguments
add = lambda a, b: a + b
print(add(3, 7))         # Expected: 10

# Lambda with condition
check_pass = lambda score: "Pass" if score >= 50 else "Fail"
print(check_pass(75))    # Expected: Pass
print(check_pass(30))    # Expected: Fail

# ─────────────────────────────────────────
# PART 2: map()
# ─────────────────────────────────────────
# map(function, iterable)
# Applies function to EVERY item in the list.
# Returns a map object → wrap in list() to see results.

urls = [
    "https://EXAMPLE.COM/LOGIN",
    "https://EXAMPLE.COM/HOME",
    "https://EXAMPLE.COM/DASHBOARD",
]

# Convert all URLs to lowercase
lower_urls = list(map(lambda u: u.lower(), urls))
print(lower_urls)
# Expected:
# ['https://example.com/login', 'https://example.com/home', 'https://example.com/dashboard']

# Extract page name from each URL
page_names = list(map(lambda u: u.split("/")[-1], lower_urls))
print(page_names)
# Expected: ['login', 'home', 'dashboard']

# Add a prefix to selectors
selectors = ["username", "password", "login-btn"]
css_selectors = list(map(lambda s: f"#{s}", selectors))
print(css_selectors)
# Expected: ['#username', '#password', '#login-btn']

# ─────────────────────────────────────────
# PART 3: filter()
# ─────────────────────────────────────────
# filter(function, iterable)
# Keeps only items where function returns True.
# Returns a filter object → wrap in list() to see results.

all_urls = [
    "https://site.com/login",
    "https://site.com/home",
    "https://site.com/login/admin",
    "https://site.com/products",
    "https://site.com/logout",
]

# Keep only login-related URLs
login_urls = list(filter(lambda u: "login" in u, all_urls))
print(login_urls)
# Expected: ['https://site.com/login', 'https://site.com/login/admin']

# Keep URLs that are NOT logout
active_urls = list(filter(lambda u: "logout" not in u, all_urls))
print(active_urls)
# Expected: ['https://site.com/login', 'https://site.com/home',
#            'https://site.com/login/admin', 'https://site.com/products']

# Filter test scores — keep only passed
scores = [45, 82, 33, 91, 50, 29, 76]
passed = list(filter(lambda s: s >= 50, scores))
print(passed)
# Expected: [82, 91, 50, 76]

# ─────────────────────────────────────────
# PART 4: sorted() with lambda key
# ─────────────────────────────────────────
# In automation: sort test results, sort config entries

names = ["Charlie", "alice", "BOB", "dave"]

# Sort ignoring case
sorted_names = sorted(names, key=lambda n: n.lower())
print(sorted_names)
# Expected: ['alice', 'BOB', 'Charlie', 'dave']

# Sort list of dicts by a key — common in automation test data
test_cases = [
    {"name": "Login Test",   "priority": 2},
    {"name": "Logout Test",  "priority": 1},
    {"name": "Payment Test", "priority": 3},
]

sorted_tests = sorted(test_cases, key=lambda t: t["priority"])
for t in sorted_tests:
    print(f"Priority {t['priority']}: {t['name']}")
# Expected:
# Priority 1: Logout Test
# Priority 2: Login Test
# Priority 3: Payment Test

# Sort by string length
words = ["login", "ui", "automation", "test"]
by_length = sorted(words, key=lambda w: len(w))
print(by_length)
# Expected: ['ui', 'test', 'login', 'automation']

# ─────────────────────────────────────────
# PART 5: Combining map + filter
# ─────────────────────────────────────────

raw_selectors = ["  #username ", "  #password ", "  ", "  #btn  ", ""]

# Step 1: strip whitespace from all
stripped = list(map(lambda s: s.strip(), raw_selectors))
print(stripped)
# Expected: ['#username', '#password', '', '#btn', '']

# Step 2: filter out empty strings
valid_selectors = list(filter(lambda s: s != "", stripped))
print(valid_selectors)
# Expected: ['#username', '#password', '#btn']

# ─────────────────────────────────────────
# PART 6: Using lambda with max() and min()
# ─────────────────────────────────────────

results = [
    {"test": "Login",   "duration": 3.2},
    {"test": "Search",  "duration": 1.1},
    {"test": "Checkout","duration": 5.8},
]

slowest = max(results, key=lambda r: r["duration"])
fastest = min(results, key=lambda r: r["duration"])

print(f"Slowest test: {slowest['test']} ({slowest['duration']}s)")
# Expected: Slowest test: Checkout (5.8s)

print(f"Fastest test: {fastest['test']} ({fastest['duration']}s)")
# Expected: Fastest test: Search (1.1s)

# ─────────────────────────────────────────
# QUESTIONS
# ─────────────────────────────────────────
"""
 Q1. What is the syntax of a lambda function?
 Q2. What is the difference between map() and filter()?
 Q3. What does sorted(list, key=lambda x: x["name"]) do?
 Q4. Why do you need to wrap map() and filter() in list()?
 Q5. Rewrite this lambda as a def function: lambda x: x * 2 + 1
 Q6. Write a lambda that checks if a URL starts with "https".
 Q7. Use filter() to keep only test names longer than 5 characters.
 Q8. Use map() to add "test_" prefix to each item in ["login","logout","home"].
 Q9. Sort this list by duration (desc): [{"name":"A","dur":2},{"name":"B","dur":5}]
Q10. Combine map and filter to strip and remove empty strings from a list.
"""
