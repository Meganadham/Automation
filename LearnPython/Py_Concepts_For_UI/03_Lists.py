# ================================================================
#  CONCEPT 03 — LISTS
#  Why in UI Automation: test data, multiple selectors, element lists
# ================================================================

# ── WHAT IS A LIST? ──────────────────────────────────────────────
# An ordered, mutable (changeable) collection of items.
# Can hold any data type — even mixed types.

browsers  = ["chromium", "firefox", "webkit"]
selectors = ["#username", "#password", "#submit"]
timeouts  = [5000, 10000, 30000]
mixed     = ["admin", 30, True, 9.99]

print(browsers)    # ['chromium', 'firefox', 'webkit']
print(len(browsers))  # 3

# ── INDEXING ─────────────────────────────────────────────────────
# Index:    0          1          2
#        chromium    firefox    webkit
# Negative: -3         -2         -1

print(browsers[0])    # chromium   (first)
print(browsers[-1])   # webkit     (last)
print(browsers[1])    # firefox

# ── SLICING ──────────────────────────────────────────────────────
nums = [10, 20, 30, 40, 50]

print(nums[1:4])      # [20, 30, 40]   (index 1 to 3)
print(nums[:3])       # [10, 20, 30]   (start to index 2)
print(nums[2:])       # [30, 40, 50]   (index 2 to end)
print(nums[::2])      # [10, 30, 50]   (every 2nd)
print(nums[::-1])     # [50, 40, 30, 20, 10]  (reversed)

# ── ADD ITEMS ────────────────────────────────────────────────────
fruits = ["apple", "banana"]

fruits.append("cherry")         # add to end
print(fruits)                   # ['apple', 'banana', 'cherry']

fruits.insert(1, "mango")       # insert at position 1
print(fruits)                   # ['apple', 'mango', 'banana', 'cherry']

fruits.extend(["grape", "kiwi"]) # add multiple items
print(fruits)                   # ['apple', 'mango', 'banana', 'cherry', 'grape', 'kiwi']

# ── REMOVE ITEMS ─────────────────────────────────────────────────
fruits.remove("mango")          # remove by VALUE (first match)
print(fruits)                   # ['apple', 'banana', 'cherry', 'grape', 'kiwi']

popped = fruits.pop()           # remove & return LAST item
print(popped)                   # kiwi
print(fruits)                   # ['apple', 'banana', 'cherry', 'grape']

popped_idx = fruits.pop(1)      # remove & return at index 1
print(popped_idx)               # banana
print(fruits)                   # ['apple', 'cherry', 'grape']

del fruits[0]                   # delete at index 0
print(fruits)                   # ['cherry', 'grape']

fruits.clear()                  # remove ALL items
print(fruits)                   # []

# ── SEARCHING ────────────────────────────────────────────────────
colors = ["red", "green", "blue", "green"]

print("blue" in colors)         # True
print("pink" in colors)         # False

print(colors.index("green"))    # 1  (first occurrence)
print(colors.count("green"))    # 2  (how many times)

# ── SORTING ──────────────────────────────────────────────────────
numbers = [3, 1, 4, 1, 5, 9, 2, 6]

numbers.sort()                  # sort IN PLACE (modifies original)
print(numbers)                  # [1, 1, 2, 3, 4, 5, 6, 9]

numbers.sort(reverse=True)      # descending
print(numbers)                  # [9, 6, 5, 4, 3, 2, 1, 1]

names = ["Charlie", "alice", "Bob"]
sorted_names = sorted(names, key=str.lower)   # sorted() returns NEW list
print(sorted_names)             # ['alice', 'Bob', 'Charlie']

numbers2 = [3, 1, 4, 1, 5]
rev = list(reversed(numbers2))  # reversed() → iterator → convert to list
print(rev)                      # [5, 1, 4, 1, 3]

# ── LOOPS WITH LISTS ─────────────────────────────────────────────
test_urls = [
    "https://app.com/login",
    "https://app.com/home",
    "https://app.com/profile",
]

# Basic for loop
for url in test_urls:
    print(f"Visiting: {url}")
# Visiting: https://app.com/login
# Visiting: https://app.com/home
# Visiting: https://app.com/profile

# enumerate — get index AND value
for i, url in enumerate(test_urls):
    print(f"[{i}] {url}")
# [0] https://app.com/login
# [1] https://app.com/home
# [2] https://app.com/profile

# ── NESTED LISTS ─────────────────────────────────────────────────
# Matrix or table data in automation
test_data = [
    ["admin",  "pass123",  "Dashboard"],
    ["user1",  "wrong",    "Invalid credentials"],
    ["",       "",         "Required field"],
]

for row in test_data:
    username, password, expected = row
    print(f"User: {username!r:8} | Pass: {password!r:10} | Expect: {expected}")
# User: 'admin'   | Pass: 'pass123'    | Expect: Dashboard
# User: 'user1'   | Pass: 'wrong'      | Expect: Invalid credentials
# User: ''        | Pass: ''           | Expect: Required field

# ── USEFUL FUNCTIONS ─────────────────────────────────────────────
scores = [88, 95, 72, 60, 99]

print(min(scores))    # 60
print(max(scores))    # 99
print(sum(scores))    # 414
print(len(scores))    # 5

# ── COPY A LIST ──────────────────────────────────────────────────
original = [1, 2, 3]

# WRONG — both point to same list
alias = original
alias.append(4)
print(original)   # [1, 2, 3, 4]  ← original also changed!

# CORRECT — make a copy
original2 = [1, 2, 3]
copy = original2.copy()        # or: copy = original2[:]
copy.append(4)
print(original2)  # [1, 2, 3]   ← original unchanged
print(copy)       # [1, 2, 3, 4]

# ── LIST FROM OTHER TYPES ─────────────────────────────────────────
print(list(range(1, 6)))        # [1, 2, 3, 4, 5]
print(list("hello"))            # ['h', 'e', 'l', 'l', 'o']
print(list((10, 20, 30)))       # [10, 20, 30]  ← tuple to list

# ── AUTOMATION EXAMPLE ────────────────────────────────────────────
# Verify all required links appear on homepage
expected_links = ["Home", "About", "Services", "Contact"]
actual_links   = ["Home", "About", "Services", "Contact", "Blog"]

missing = [link for link in expected_links if link not in actual_links]

if missing:
    print(f"FAIL — Missing links: {missing}")
else:
    print("PASS — All expected links found")
# PASS — All expected links found

# ── QUESTIONS ────────────────────────────────────────────────────
"""
 Q1. What is the difference between append() and extend()?
     append(["a","b"]) adds ONE item (a nested list)
     extend(["a","b"]) adds TWO items (flattens and merges)

 Q2. What does pop() do without an argument?
     Expected: removes and returns the LAST element

 Q3. What is the output of:
     x = [1, 2, 3, 4, 5]
     print(x[1:4:2])
     Expected: [2, 4]

 Q4. How do you remove duplicate values from a list?
     Expected: list(set(original_list))

 Q5. What does enumerate() give you in a for loop?
     Expected: both the index and the value of each item
"""
