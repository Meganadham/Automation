# ================================================================
#  CONCEPT 04 — DICTIONARIES
#  Why in UI Automation: config, credentials, test data, JSON
# ================================================================

# ── WHAT IS A DICTIONARY? ────────────────────────────────────────
# A collection of KEY → VALUE pairs.
# Keys must be unique. Values can be any type.
# Ordered (Python 3.7+), mutable.

# ── CREATING A DICTIONARY ────────────────────────────────────────
config = {
    "browser":  "chromium",
    "headless": False,
    "timeout":  30000,
    "base_url": "https://example.com"
}

user = {
    "username": "admin",
    "password": "secret123",
    "role":     "admin",
    "active":   True
}

print(config)
# {'browser': 'chromium', 'headless': False, 'timeout': 30000, 'base_url': 'https://example.com'}

# ── ACCESSING VALUES ─────────────────────────────────────────────

# Method 1: dict[key]  — raises KeyError if key doesn't exist
print(config["browser"])     # chromium
print(user["username"])      # admin

# Method 2: dict.get(key)  — returns None if key missing (SAFE)
print(config.get("timeout"))           # 30000
print(config.get("retry"))             # None
print(config.get("retry", 3))          # 3  ← default value if key missing

# ── ADDING / UPDATING VALUES ─────────────────────────────────────
config["retry"] = 3                    # add new key
config["browser"] = "firefox"          # update existing key
print(config["browser"])               # firefox
print(config["retry"])                 # 3

# update() — merge another dict in
extra = {"screenshot": True, "video": False}
config.update(extra)
print(config)
# {'browser': 'firefox', 'headless': False, 'timeout': 30000,
#  'base_url': 'https://example.com', 'retry': 3,
#  'screenshot': True, 'video': False}

# ── DELETING KEYS ────────────────────────────────────────────────
del config["video"]                    # removes key
removed = config.pop("screenshot")     # removes key & returns value
print(removed)                         # True
print("screenshot" in config)          # False

# ── CHECKING IF KEY EXISTS ───────────────────────────────────────
print("browser" in config)             # True
print("proxy"   in config)             # False

# ── LOOPING THROUGH A DICTIONARY ─────────────────────────────────
print("\n--- Keys only ---")
for key in config:
    print(key)
# browser
# headless
# timeout
# base_url
# retry

print("\n--- Values only ---")
for value in config.values():
    print(value)

print("\n--- Keys & Values ---")
for key, value in config.items():
    print(f"{key:12} → {value}")
# browser      → firefox
# headless     → False
# timeout      → 30000
# base_url     → https://example.com
# retry        → 3

# ── NESTED DICTIONARY ────────────────────────────────────────────
# Very common with JSON API responses and complex test data

test_user = {
    "id":    101,
    "name":  "Alice",
    "address": {
        "city":    "Chennai",
        "pincode": "600001"
    },
    "roles": ["admin", "editor"]
}

# Access nested values
print(test_user["address"]["city"])    # Chennai
print(test_user["roles"][0])           # admin
print(test_user.get("address", {}).get("pincode"))  # 600001 (safe)

# ── DICTIONARY METHODS SUMMARY ───────────────────────────────────
sample = {"a": 1, "b": 2, "c": 3}

print(sample.keys())           # dict_keys(['a', 'b', 'c'])
print(sample.values())         # dict_values([1, 2, 3])
print(sample.items())          # dict_items([('a', 1), ('b', 2), ('c', 3)])
print(len(sample))             # 3

# Copy a dictionary
copy = sample.copy()
copy["d"] = 4
print(sample)   # {'a': 1, 'b': 2, 'c': 3}   ← original unchanged
print(copy)     # {'a': 1, 'b': 2, 'c': 3, 'd': 4}

# Clear all items
temp = {"x": 10}
temp.clear()
print(temp)     # {}

# ── setdefault() — set value only if key not already present ─────
settings = {"theme": "dark"}
settings.setdefault("language", "en")   # key didn't exist → adds it
settings.setdefault("theme", "light")   # key exists       → does NOT change
print(settings)   # {'theme': 'dark', 'language': 'en'}

# ── DICT COMPREHENSION ───────────────────────────────────────────
# Build a dict quickly from a list
pages = ["login", "home", "profile", "dashboard"]
page_selectors = {page: f"#{page}-btn" for page in pages}
print(page_selectors)
# {'login': '#login-btn', 'home': '#home-btn',
#  'profile': '#profile-btn', 'dashboard': '#dashboard-btn'}

# ── AUTOMATION: TEST DATA AS LIST OF DICTS ───────────────────────
login_cases = [
    {"username": "admin",  "password": "pass123", "expected": "Dashboard"},
    {"username": "user1",  "password": "wrong",   "expected": "Invalid credentials"},
    {"username": "",       "password": "",         "expected": "Required field"},
]

for case in login_cases:
    print(f"Testing: {case['username']!r:8} → expect: {case['expected']}")
# Testing: 'admin'   → expect: Dashboard
# Testing: 'user1'   → expect: Invalid credentials
# Testing: ''        → expect: Required field

# ── QUESTIONS ────────────────────────────────────────────────────
"""
 Q1. What is the difference between dict["key"] and dict.get("key")?
     dict["key"]       → raises KeyError if key not found
     dict.get("key")   → returns None (or default) if key not found

 Q2. What is the output of:
     d = {"a": 1, "b": 2}
     print(d.get("c", 99))
     Expected: 99

 Q3. How do you merge two dictionaries?
     Expected: d1.update(d2)   OR   {**d1, **d2}  (Python 3.9+: d1 | d2)

 Q4. What happens if you use del on a key that doesn't exist?
     Expected: KeyError is raised

 Q5. How do you create this dict using comprehension:
     {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}
     Expected: {n: n**2 for n in range(1, 6)}
"""
