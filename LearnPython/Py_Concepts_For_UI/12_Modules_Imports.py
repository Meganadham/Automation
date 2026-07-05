# ================================================================
#  CONCEPT 12 — MODULES & IMPORTS
#  Why in UI Automation: os, json, csv, datetime, pathlib, time, re
# ================================================================

# ── WHAT IS A MODULE? ────────────────────────────────────────────
# A module = a Python file (.py) with reusable code
# Python has built-in modules, third-party modules (pip install), and your own

# ── IMPORT STYLES ────────────────────────────────────────────────
import os                            # import the whole module
import json                          # import the whole module
from datetime import datetime        # import ONE thing from a module
from pathlib import Path             # import ONE class
from collections import defaultdict  # import ONE class
import csv
import re
import time
import random

# ── os — Operating System interface ──────────────────────────────
print("--- os module ---")

# Current working directory
print(os.getcwd())                      # /home/user/Documents/...

# Environment variables (store tokens, URLs here — NOT in code)
home = os.environ.get("HOME", "/tmp")
print(f"HOME: {home}")

path = os.environ.get("BASE_URL", "https://staging.example.com")
print(f"BASE_URL: {path}")

# File & folder operations
os.makedirs("temp_dir", exist_ok=True)
print(os.path.exists("temp_dir"))       # True
print(os.path.isdir("temp_dir"))        # True

full_path = os.path.join("temp_dir", "report.html")
print(full_path)                        # temp_dir/report.html

print(os.path.basename(full_path))      # report.html
print(os.path.dirname(full_path))       # temp_dir
print(os.path.splitext("report.html"))  # ('report', '.html')

# List files
for f in os.listdir("."):
    if f.endswith(".py"):
        print(f"  {f}")

# ── json — read/write JSON ────────────────────────────────────────
print("\n--- json module ---")

# Python dict → JSON string
config = {"browser": "chromium", "headless": False, "timeout": 30000}
json_string = json.dumps(config)
print(json_string)
# {"browser": "chromium", "headless": false, "timeout": 30000}

json_pretty = json.dumps(config, indent=2)
print(json_pretty)
# {
#   "browser": "chromium",
#   "headless": false,
#   "timeout": 30000
# }

# JSON string → Python dict
raw = '{"user": "admin", "active": true}'
data = json.loads(raw)
print(data["user"])     # admin
print(type(data))       # <class 'dict'>

# Write to / read from JSON file
with open("temp_config.json", "w") as f:
    json.dump(config, f, indent=2)

with open("temp_config.json", "r") as f:
    loaded = json.load(f)
print(loaded["browser"])    # chromium

# ── datetime — timestamps ─────────────────────────────────────────
print("\n--- datetime module ---")

now = datetime.now()
print(now)                                          # 2026-07-04 12:34:56.789
print(now.year, now.month, now.day)                # 2026 7 4
print(now.strftime("%Y-%m-%d"))                    # 2026-07-04
print(now.strftime("%d/%m/%Y %H:%M:%S"))           # 04/07/2026 12:34:56

# Use for screenshot/report filenames
timestamp = now.strftime("%Y%m%d_%H%M%S")
screenshot_name = f"screenshot_{timestamp}.png"
print(screenshot_name)                             # screenshot_20260704_123456.png

# ── pathlib — modern file path handling ──────────────────────────
print("\n--- pathlib module ---")

reports_dir = Path("reports")
reports_dir.mkdir(exist_ok=True)

report_file = reports_dir / "test_report.html"    # / operator joins paths
print(report_file)                                 # reports/test_report.html
print(report_file.name)                            # test_report.html
print(report_file.suffix)                          # .html
print(report_file.stem)                            # test_report
print(report_file.parent)                          # reports

# Check existence
print(report_file.exists())                        # False (not created yet)

# Write & Read with pathlib
log_path = reports_dir / "run.log"
log_path.write_text("Test run started\n")
print(log_path.read_text())                        # Test run started

# ── re — regular expressions ──────────────────────────────────────
print("\n--- re module ---")

text = "Error: Element #login-btn not found after 30000ms"

# Search for a pattern
match = re.search(r"\d+ms", text)
if match:
    print(f"Found: {match.group()}")   # 30000ms

# Find all numbers
numbers = re.findall(r"\d+", text)
print(numbers)                          # ['30000']

# Check if URL is valid format
def is_valid_url(url):
    pattern = r"^https?://[^\s/$.?#].[^\s]*$"
    return bool(re.match(pattern, url))

print(is_valid_url("https://example.com"))      # True
print(is_valid_url("ftp://bad.com"))            # False
print(is_valid_url("not a url"))                # False

# ── random — test data generation ────────────────────────────────
print("\n--- random module ---")
print(random.randint(1, 100))          # random int between 1 and 100

items = ["admin", "user1", "guest", "moderator"]
print(random.choice(items))            # random item from list
random.shuffle(items)
print(items)                           # shuffled list

# Generate random username for test data
import string
def random_email():
    chars = string.ascii_lowercase
    name  = "".join(random.choices(chars, k=6))
    return f"{name}@test.com"

print(random_email())   # e.g. xkfjql@test.com

# ── time — delays & timing ────────────────────────────────────────
print("\n--- time module ---")

start = time.time()
# time.sleep(1)    # pause 1 second — avoid in automation; use explicit waits
end   = time.time()
print(f"Elapsed: {end - start:.4f}s")   # ~0.0001s (no sleep here)

# Measure how long an action takes
def measure(fn, *args):
    t0 = time.time()
    result = fn(*args)
    t1 = time.time()
    print(f"  '{fn.__name__}' took {t1 - t0:.4f}s")
    return result

def dummy_action():
    total = sum(range(500_000))
    return total

measure(dummy_action)    # 'dummy_action' took ~0.02s

# ── YOUR OWN MODULE ───────────────────────────────────────────────
# Create a file: helpers.py
helpers_code = '''
# helpers.py
BASE_URL = "https://example.com"

def build_url(path):
    return f"{BASE_URL}/{path.lstrip('/')}"

def log(message):
    from datetime import datetime
    ts = datetime.now().strftime("%H:%M:%S")
    print(f"[{ts}] {message}")
'''

with open("helpers.py", "w") as f:
    f.write(helpers_code)

# Now import your own module
import helpers
print(helpers.build_url("dashboard"))   # https://example.com/dashboard
helpers.log("Browser launched")         # [12:34:56] Browser launched

# ── if __name__ == "__main__" ──────────────────────────────────────
# When a .py file is run directly: __name__ == "__main__"
# When a .py file is imported:    __name__ == "module_name"
# This block runs ONLY when the file is run directly, not when imported

if __name__ == "__main__":
    print("\nRunning as main script")
    helpers.log("Starting test suite")

# ── CLEANUP ──────────────────────────────────────────────────────
os.remove("temp_config.json")
os.remove("helpers.py")
import shutil
if os.path.exists("temp_dir"):
    shutil.rmtree("temp_dir")

# ── QUESTIONS ────────────────────────────────────────────────────
"""
 Q1. What is the difference between these two imports?
     import os
     from os import path
     Expected:
     import os     → access as os.path.exists(...)
     from os import path → access as path.exists(...)

 Q2. How do you read a JSON config file into a Python dict?
     Expected:
     with open("config.json") as f:
         config = json.load(f)

 Q3. How do you get today's date as "2026-07-04"?
     Expected: datetime.now().strftime("%Y-%m-%d")

 Q4. What does if __name__ == "__main__": do?
     Expected: code inside runs ONLY when file is executed directly,
     NOT when imported as a module

 Q5. What is the advantage of pathlib.Path over os.path?
     Expected: cleaner syntax using / operator,
     OOP-style (path.name, path.stem, path.exists()),
     works cross-platform automatically
"""
