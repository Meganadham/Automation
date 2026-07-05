# ================================================================
#  CONCEPT 02 — STRINGS & f-STRINGS
#  Why in UI Automation: build URLs, compare page text, selectors
# ================================================================

# ── CREATING STRINGS ─────────────────────────────────────────────
s1 = "Hello"           # double quotes
s2 = 'World'           # single quotes — both are same
s3 = """This is
a multi-line
string"""              # triple quotes

print(s1)              # Hello
print(s2)              # World
print(s3)
# This is
# a multi-line
# string

# ── CONCATENATION & REPETITION ───────────────────────────────────
first = "Hello"
second = "Python"

joined  = first + ", " + second + "!"
print(joined)          # Hello, Python!

repeated = "ha" * 3
print(repeated)        # hahaha

# ── f-STRINGS (Formatted String Literals) ────────────────────────
# Syntax: f"...{variable}..."  — most common in automation
user_id  = 5
base_url = "https://example.com"

profile_url = f"{base_url}/user/{user_id}/profile"
print(profile_url)     # https://example.com/user/5/profile

name  = "Admin"
score = 98.5
print(f"User: {name}, Score: {score:.2f}")   # User: Admin, Score: 98.50
# :.2f → format float to 2 decimal places

# Expressions inside f-strings
a, b = 10, 3
print(f"{a} + {b} = {a + b}")    # 10 + 3 = 13
print(f"Is even: {a % 2 == 0}")  # Is even: True

# ── STRING LENGTH ─────────────────────────────────────────────────
text = "Welcome, Admin!"
print(len(text))       # 15

# ── INDEXING & SLICING ────────────────────────────────────────────
# Index:    0  1  2  3  4  5  6  7  8  9 10 11 12 13 14
# Char:     W  e  l  c  o  m  e  ,     A  d  m  i  n  !
# Negative:-15-14-13-12...                             -1

print(text[0])         # W        (first character)
print(text[-1])        # !        (last character)
print(text[0:7])       # Welcome  (index 0 to 6)
print(text[9:14])      # Admin    (index 9 to 13)
print(text[:7])        # Welcome  (from start to 6)
print(text[9:])        # Admin!   (from 9 to end)
print(text[::2])       # Wloe dm! (every 2nd character)
print(text[::-1])      # !nmdA ,emocleW  (reversed)

# ── COMMON STRING METHODS ─────────────────────────────────────────
url      = "  https://Example.COM/Login  "
heading  = "Welcome to the Dashboard"
sentence = "apple,banana,cherry"

# strip / lstrip / rstrip — remove whitespace
print(url.strip())             # https://Example.COM/Login
print(url.lstrip())            # https://Example.COM/Login   (trailing space remains)
print(url.rstrip())            #   https://Example.COM/Login (leading space remains)

# upper / lower / title / capitalize
print(heading.upper())         # WELCOME TO THE DASHBOARD
print(heading.lower())         # welcome to the dashboard
print(heading.title())         # Welcome To The Dashboard
print("hello".capitalize())    # Hello

# replace
print(heading.replace("Dashboard", "Homepage"))
# Welcome to the Homepage

# split — turns string into list
items = sentence.split(",")
print(items)                   # ['apple', 'banana', 'cherry']

path  = "/home/user/reports/result.html"
parts = path.split("/")
print(parts)                   # ['', 'home', 'user', 'reports', 'result.html']
print(parts[-1])               # result.html  ← just the filename

# join — turns list back into string
words = ["Python", "is", "awesome"]
print(" ".join(words))         # Python is awesome
print("-".join(words))         # Python-is-awesome

# find / index — position of substring (-1 if not found)
print(heading.find("Dashboard"))   # 15
print(heading.find("xyz"))         # -1   (not found)

# count — how many times a substring appears
text2 = "banana"
print(text2.count("a"))        # 3

# startswith / endswith — check prefix/suffix
url2 = "https://example.com"
print(url2.startswith("https"))   # True
print(url2.endswith(".com"))      # True
print(url2.startswith("http://")) # False

# in — check if substring exists
print("example" in url2)         # True
print("google"  in url2)         # False

# ── STRIP IN AUTOMATION ───────────────────────────────────────────
# Page text often has leading/trailing whitespace
raw_text = "  Order Placed Successfully!  "
clean    = raw_text.strip()
print(clean == "Order Placed Successfully!")   # True

# ── USEFUL: isdigit, isalpha, isalnum ────────────────────────────
print("123".isdigit())      # True   — all digits
print("abc".isalpha())      # True   — all letters
print("abc123".isalnum())   # True   — letters + digits
print("".isdigit())         # False  — empty string

# ── MULTILINE f-STRING ────────────────────────────────────────────
test_name   = "Login Test"
status      = "PASSED"
duration    = 1.23
report_line = (
    f"Test   : {test_name}\n"
    f"Status : {status}\n"
    f"Time   : {duration}s"
)
print(report_line)
# Test   : Login Test
# Status : PASSED
# Time   : 1.23s

# ── QUESTIONS ────────────────────────────────────────────────────
"""
 Q1. What does s[::-1] produce for s = "Python"?
     Expected: nohtyP

 Q2. How do you check if "Login" appears in a page title string?
     Expected: use  "Login" in page_title  → True/False

 Q3. What is the output of:
     url = "https://site.com/login"
     print(url.split("/")[-1])
     Expected: login

 Q4. How do you build this URL dynamically:
     https://shop.com/product/42/details
     Expected: f"https://shop.com/product/{product_id}/details"

 Q5. What does "  hello  ".strip().upper() produce?
     Expected: HELLO
"""
