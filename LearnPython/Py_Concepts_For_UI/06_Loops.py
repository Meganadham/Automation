# ================================================================
#  CONCEPT 06 — LOOPS (for / while / break / continue)
#  Why in UI Automation: repeat actions, iterate test data, retry
# ================================================================

# ── FOR LOOP — iterate over a sequence ──────────────────────────
print("--- Basic for loop ---")
browsers = ["chromium", "firefox", "webkit"]

for browser in browsers:
    print(f"Testing on: {browser}")
# Testing on: chromium
# Testing on: firefox
# Testing on: webkit

# ── range() — generate numbers ───────────────────────────────────
print("\n--- range() ---")
for i in range(5):            # 0, 1, 2, 3, 4
    print(i, end=" ")
print()
# 0 1 2 3 4

for i in range(1, 6):         # 1, 2, 3, 4, 5
    print(i, end=" ")
print()
# 1 2 3 4 5

for i in range(0, 11, 2):     # 0, 2, 4, 6, 8, 10  (step 2)
    print(i, end=" ")
print()
# 0 2 4 6 8 10

for i in range(5, 0, -1):     # 5, 4, 3, 2, 1  (countdown)
    print(i, end=" ")
print()
# 5 4 3 2 1

# ── enumerate() — get index + value ──────────────────────────────
print("\n--- enumerate() ---")
urls = ["https://app.com/login", "https://app.com/home", "https://app.com/cart"]

for index, url in enumerate(urls):
    print(f"[{index}] {url}")
# [0] https://app.com/login
# [1] https://app.com/home
# [2] https://app.com/cart

for index, url in enumerate(urls, start=1):   # start index at 1
    print(f"Test {index}: {url}")
# Test 1: https://app.com/login
# Test 2: https://app.com/home
# Test 3: https://app.com/cart

# ── zip() — loop two lists together ──────────────────────────────
print("\n--- zip() ---")
usernames = ["admin", "user1", "guest"]
passwords = ["pass123", "wrong", ""]

for user, pwd in zip(usernames, passwords):
    print(f"Login → {user!r:8} / {pwd!r}")
# Login → 'admin'   / 'pass123'
# Login → 'user1'   / 'wrong'
# Login → 'guest'   / ''

# ── Loop over a string ────────────────────────────────────────────
print("\n--- String loop ---")
for char in "Python":
    print(char, end="-")
print()
# P-y-t-h-o-n-

# ── Loop over a dictionary ────────────────────────────────────────
print("\n--- Dict loop ---")
config = {"browser": "chromium", "headless": False, "timeout": 30000}

for key, value in config.items():
    print(f"{key:10} = {value}")
# browser    = chromium
# headless   = False
# timeout    = 30000

# ── WHILE LOOP — repeat until condition is False ─────────────────
print("\n--- while loop ---")
count = 1
while count <= 5:
    print(f"Count: {count}")
    count += 1
# Count: 1
# Count: 2
# Count: 3
# Count: 4
# Count: 5

# Retry pattern — most common use in automation
print("\n--- retry pattern ---")
retry     = 0
max_retry = 3
success   = False

while retry < max_retry:
    retry += 1
    print(f"Attempt {retry}...")
    if retry == 2:          # simulate success on 2nd try
        success = True
        break
    print("  Failed, retrying...")

if success:
    print("Action succeeded!")
else:
    print("All retries exhausted.")
# Attempt 1...
#   Failed, retrying...
# Attempt 2...
# Action succeeded!

# ── break — exit loop immediately ────────────────────────────────
print("\n--- break ---")
numbers = [5, 12, 3, 8, 20, 1]

for num in numbers:
    if num > 10:
        print(f"Found value > 10: {num}")
        break              # stop as soon as first match found
    print(f"  Checked: {num}")
# Checked: 5
# Found value > 10: 12

# ── continue — skip current iteration ────────────────────────────
print("\n--- continue ---")
items = ["login", "", "home", None, "profile", ""]

for item in items:
    if not item:           # skip empty / None
        continue
    print(f"Processing: {item}")
# Processing: login
# Processing: home
# Processing: profile

# ── else with loops ──────────────────────────────────────────────
# else block runs if loop completes WITHOUT hitting break
print("\n--- for...else ---")
selectors = ["#header", "#nav", "#main", "#footer"]
target    = "#sidebar"

for sel in selectors:
    if sel == target:
        print(f"Found: {target}")
        break
else:
    print(f"'{target}' not found in selectors")
# '#sidebar' not found in selectors

# ── NESTED LOOPS ─────────────────────────────────────────────────
print("\n--- Nested loops (test matrix) ---")
browsers2  = ["chromium", "firefox"]
env_urls   = ["https://staging.app.com", "https://prod.app.com"]

for browser in browsers2:
    for url in env_urls:
        print(f"  Run: {browser:10} on {url}")
# Run: chromium   on https://staging.app.com
# Run: chromium   on https://prod.app.com
# Run: firefox    on https://staging.app.com
# Run: firefox    on https://prod.app.com

# ── AUTOMATION EXAMPLE: Loop test data ───────────────────────────
print("\n--- Automation test loop ---")
test_cases = [
    {"user": "admin",  "pass": "pass123", "expected": "PASS"},
    {"user": "user1",  "pass": "wrongpw", "expected": "FAIL"},
    {"user": "",       "pass": "",        "expected": "FAIL"},
]

for i, case in enumerate(test_cases, start=1):
    # Simulate: real test would use page.fill() etc.
    if case["user"] == "admin" and case["pass"] == "pass123":
        result = "PASS"
    else:
        result = "FAIL"

    status = "✓" if result == case["expected"] else "✗"
    print(f"  TC{i} [{status}] user={case['user']!r:8} → {result}")
# TC1 [✓] user='admin'   → PASS
# TC2 [✓] user='user1'   → FAIL
# TC3 [✓] user=''        → FAIL

# ── QUESTIONS ────────────────────────────────────────────────────
"""
 Q1. What is the output of list(range(2, 10, 3))?
     Expected: [2, 5, 8]

 Q2. What does enumerate(items, start=1) do?
     Expected: gives (1, item1), (2, item2)... instead of starting at 0

 Q3. What is the difference between break and continue?
     break     → exits the loop entirely
     continue  → skips current iteration, loop continues

 Q4. When does the else block of a for loop run?
     Expected: only when the loop finishes WITHOUT a break

 Q5. Write a while loop that asks for a password and stops
     when the user enters "quit". (Pseudo-code is fine)
     Expected:
     while True:
         pw = input("Password: ")
         if pw == "quit": break
         print("Wrong, try again")
"""
