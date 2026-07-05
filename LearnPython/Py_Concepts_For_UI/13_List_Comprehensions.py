# ================================================================
#  CONCEPT 13 — LIST COMPREHENSIONS
#  Why in UI Automation: filter test data, extract values, transform lists
# ================================================================

# ── WHAT IS A LIST COMPREHENSION? ────────────────────────────────
# Compact way to build a new list in ONE line
# Syntax: [expression  for item in iterable  if condition]

# ── BASIC EXAMPLE — Traditional vs Comprehension ─────────────────
print("--- Traditional loop ---")
squares_loop = []
for n in range(1, 6):
    squares_loop.append(n ** 2)
print(squares_loop)    # [1, 4, 9, 16, 25]

print("--- List comprehension ---")
squares_comp = [n ** 2 for n in range(1, 6)]
print(squares_comp)    # [1, 4, 9, 16, 25]

# ── FILTERING — add an if condition ──────────────────────────────
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

evens = [n for n in numbers if n % 2 == 0]
print(evens)    # [2, 4, 6, 8, 10]

odds  = [n for n in numbers if n % 2 != 0]
print(odds)     # [1, 3, 5, 7, 9]

big   = [n for n in numbers if n > 6]
print(big)      # [7, 8, 9, 10]

# ── TRANSFORMATION ───────────────────────────────────────────────
words = ["hello", "WORLD", "Python", "AUTOMATION"]

lowered  = [w.lower()  for w in words]
uppered  = [w.upper()  for w in words]
titled   = [w.title()  for w in words]
lengths  = [len(w)     for w in words]

print(lowered)   # ['hello', 'world', 'python', 'automation']
print(uppered)   # ['HELLO', 'WORLD', 'PYTHON', 'AUTOMATION']
print(lengths)   # [5, 5, 6, 10]

# ── FILTER + TRANSFORM together ───────────────────────────────────
names = ["  alice  ", "", "  bob  ", None, "  charlie  ", ""]

# clean + remove empty/None in one line
clean = [n.strip() for n in names if n and n.strip()]
print(clean)    # ['alice', 'bob', 'charlie']

# ── STRING PROCESSING ────────────────────────────────────────────
urls = [
    "https://app.com/login",
    "https://app.com/home",
    "https://app.com/login/admin",
    "https://app.com/products",
    "https://app.com/logout",
]

# Filter login-related URLs
login_urls  = [u for u in urls if "login" in u]
print(login_urls)   # ['https://app.com/login', 'https://app.com/login/admin']

# Extract page names from URLs
page_names = [u.split("/")[-1] for u in urls]
print(page_names)   # ['login', 'home', 'admin', 'products', 'logout']

# Filter URLs that end with specific paths
secure_pages = [u for u in urls if u.split("/")[-1] in ["login", "logout"]]
print(secure_pages) # ['https://app.com/login', 'https://app.com/logout']

# Convert all URLs to uppercase (useful for comparison)
upper_urls = [u.upper() for u in urls]
print(upper_urls[0])   # HTTPS://APP.COM/LOGIN

# ── NESTED LIST COMPREHENSION ────────────────────────────────────
# 2D list (matrix)
matrix = [[1, 2, 3],
          [4, 5, 6],
          [7, 8, 9]]

# Flatten: [[1,2,3],[4,5,6],[7,8,9]] → [1,2,3,4,5,6,7,8,9]
flat = [item for row in matrix for item in row]
print(flat)    # [1, 2, 3, 4, 5, 6, 7, 8, 9]

# Multiply each element by 2
doubled = [[n * 2 for n in row] for row in matrix]
print(doubled)
# [[2, 4, 6], [8, 10, 12], [14, 16, 18]]

# ── DICT COMPREHENSION ───────────────────────────────────────────
# Syntax: {key_expr: value_expr  for item in iterable  if condition}

pages  = ["login", "home", "profile", "dashboard"]
selectors = {page: f"#{page}-container" for page in pages}
print(selectors)
# {'login': '#login-container', 'home': '#home-container', ...}

cubes = {n: n**3 for n in range(1, 6)}
print(cubes)
# {1: 1, 2: 8, 3: 27, 4: 64, 5: 125}

# Invert a dictionary (swap keys and values)
original = {"a": 1, "b": 2, "c": 3}
inverted = {v: k for k, v in original.items()}
print(inverted)    # {1: 'a', 2: 'b', 3: 'c'}

# Filter dict: keep only items where value > 1
filtered = {k: v for k, v in original.items() if v > 1}
print(filtered)    # {'b': 2, 'c': 3}

# ── SET COMPREHENSION ────────────────────────────────────────────
text = "hello world python automation"
unique_chars = {ch for ch in text if ch != " "}
print(len(unique_chars))   # number of unique characters

# ── AUTOMATION EXAMPLE 1: Extract test data ───────────────────────
print("\n--- Automation: extract data ---")
test_cases = [
    {"user": "admin",  "pass": "pass123", "status": "active",   "result": "PASS"},
    {"user": "user1",  "pass": "wrong",   "status": "inactive", "result": "FAIL"},
    {"user": "guest",  "pass": "guest",   "status": "active",   "result": "PASS"},
    {"user": "",       "pass": "",        "status": "active",   "result": "FAIL"},
]

# Get all users that passed
passed_users = [t["user"] for t in test_cases if t["result"] == "PASS"]
print("Passed users:", passed_users)   # ['admin', 'guest']

# Get all failed test usernames
failed = [t["user"] for t in test_cases if t["result"] == "FAIL"]
print("Failed users:", failed)          # ['user1', '']

# Count active users
active_count = len([t for t in test_cases if t["status"] == "active"])
print("Active users:", active_count)    # 3

# ── AUTOMATION EXAMPLE 2: Build URL list from base + paths ────────
print("\n--- Automation: build URLs ---")
BASE_URL = "https://app.com"
paths    = ["login", "home", "profile", "settings", "logout"]

full_urls = [f"{BASE_URL}/{path}" for path in paths]
for url in full_urls:
    print(f"  {url}")
# https://app.com/login
# https://app.com/home
# ...

# ── WHEN NOT TO USE COMPREHENSION ────────────────────────────────
# Avoid if:
# 1. The logic is complex (more than 2 conditions)
# 2. You need side effects (print, write, etc.) inside
# 3. Readability suffers

# TOO COMPLEX — use regular loop:
# result = [process(x) for x in data if condition1(x) if condition2(x) if condition3(x)]

# BETTER:
def process(x):
    return x * 2

data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
result = []
for x in data:
    if x % 2 == 0 and x > 4:
        result.append(process(x))
print(result)   # [12, 16, 20]   (6*2, 8*2, 10*2)

# ── QUESTIONS ────────────────────────────────────────────────────
"""
 Q1. Rewrite this as a list comprehension:
     result = []
     for x in range(10):
         if x % 3 == 0:
             result.append(x * 2)
     Expected: [x*2 for x in range(10) if x % 3 == 0]
     Output:   [0, 6, 12, 18]

 Q2. What is the output of:
     words = ["cat", "elephant", "dog", "hippopotamus"]
     long_words = [w for w in words if len(w) > 4]
     print(long_words)
     Expected: ['elephant', 'hippopotamus']

 Q3. Write a dict comprehension that maps 1–5 to their squares.
     Expected: {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

 Q4. What is the output of:
     matrix = [[1, 2], [3, 4], [5, 6]]
     flat = [n for row in matrix for n in row]
     print(flat)
     Expected: [1, 2, 3, 4, 5, 6]

 Q5. How do you extract all usernames from a list of dicts where
     role == "admin"?
     users = [{"name": "Alice", "role": "admin"},
              {"name": "Bob",   "role": "user"},
              {"name": "Carol", "role": "admin"}]
     Expected: [u["name"] for u in users if u["role"] == "admin"]
     Output:   ['Alice', 'Carol']
"""
