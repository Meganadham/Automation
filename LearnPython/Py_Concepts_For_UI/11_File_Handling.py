# ================================================================
#  CONCEPT 11 — FILE HANDLING
#  Why in UI Automation: read test data, write logs, save screenshots path
# ================================================================

import os
import csv
import json

# ── FILE MODES ────────────────────────────────────────────────────
# "r"  → read   (file must exist)
# "w"  → write  (creates file; OVERWRITES if exists)
# "a"  → append (creates file; adds to end if exists)
# "x"  → create (creates file; ERROR if already exists)
# "rb" → read binary  (images, PDFs)
# "wb" → write binary

# ── WRITE TO FILE ────────────────────────────────────────────────
print("--- Write to file ---")
with open("test_results.txt", "w") as f:
    f.write("Test Run: 2026-07-04\n")
    f.write("=" * 40 + "\n")
    f.write("[PASS] Login Test         (1.23s)\n")
    f.write("[PASS] Dashboard Load     (0.89s)\n")
    f.write("[FAIL] Checkout Flow      (timeout)\n")
    f.write("=" * 40 + "\n")
print("Written to test_results.txt")

# ── READ ENTIRE FILE ──────────────────────────────────────────────
print("\n--- Read entire file ---")
with open("test_results.txt", "r") as f:
    content = f.read()
print(content)
# Test Run: 2026-07-04
# ========================================
# [PASS] Login Test         (1.23s)
# [PASS] Dashboard Load     (0.89s)
# [FAIL] Checkout Flow      (timeout)
# ========================================

# ── READ LINE BY LINE ─────────────────────────────────────────────
print("--- Read line by line ---")
with open("test_results.txt", "r") as f:
    for line in f:
        print(f"  >> {line.rstrip()}")
# >> Test Run: 2026-07-04
# >> ========================================
# >> [PASS] Login Test         (1.23s)
# >> ...

# ── READ ALL LINES INTO A LIST ────────────────────────────────────
print("\n--- readlines() ---")
with open("test_results.txt", "r") as f:
    lines = f.readlines()    # each line includes '\n' at the end
print(f"Total lines: {len(lines)}")
print(f"Line 3: {lines[2].strip()}")
# Total lines: 6
# Line 3: [PASS] Login Test         (1.23s)

# ── APPEND TO FILE ────────────────────────────────────────────────
print("\n--- Append to file ---")
with open("test_results.txt", "a") as f:
    f.write("[PASS] Logout Test        (0.45s)\n")
print("Appended new result")

# ── CHECK FILE EXISTS ─────────────────────────────────────────────
print("\n--- os.path.exists ---")
if os.path.exists("test_results.txt"):
    print("File exists")
else:
    print("File NOT found")
# File exists

if not os.path.exists("missing.txt"):
    print("missing.txt does not exist — skipping")

# ── GET FILE INFO ─────────────────────────────────────────────────
size = os.path.getsize("test_results.txt")
print(f"File size: {size} bytes")

# ── WRITE/READ CSV FILE ───────────────────────────────────────────
print("\n--- CSV Write ---")
test_data = [
    ["username", "password", "expected_result"],
    ["admin",    "pass123",  "Dashboard"],
    ["user1",    "wrong",    "Invalid credentials"],
    ["",         "",         "Required field"],
]

with open("login_test_data.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(test_data)
print("CSV written: login_test_data.csv")

print("\n--- CSV Read ---")
with open("login_test_data.csv", "r") as f:
    reader = csv.DictReader(f)   # first row = headers
    for row in reader:
        print(f"  user={row['username']!r:8} pass={row['password']!r:10} expect={row['expected_result']}")
# user='admin'   pass='pass123'   expect=Dashboard
# user='user1'   pass='wrong'     expect=Invalid credentials
# user=''        pass=''          expect=Required field

# ── WRITE/READ JSON FILE ──────────────────────────────────────────
print("\n--- JSON Write ---")
config = {
    "browser":  "chromium",
    "headless": False,
    "timeout":  30000,
    "base_url": "https://example.com"
}

with open("config.json", "w") as f:
    json.dump(config, f, indent=2)
print("JSON written: config.json")

print("\n--- JSON Read ---")
with open("config.json", "r") as f:
    loaded_config = json.load(f)

print(loaded_config["browser"])    # chromium
print(loaded_config["timeout"])    # 30000

for key, value in loaded_config.items():
    print(f"  {key}: {value}")
# browser: chromium
# headless: False
# timeout: 30000
# base_url: https://example.com

# ── LIST FILES IN A DIRECTORY ─────────────────────────────────────
print("\n--- List files in current dir ---")
files = os.listdir(".")
for f in files:
    print(f"  {f}")

# ── CREATE A DIRECTORY ────────────────────────────────────────────
print("\n--- Create directory ---")
os.makedirs("reports", exist_ok=True)   # exist_ok=True → no error if exists
print("'reports' folder created (or already exists)")

# ── JOIN PATHS — cross-platform ───────────────────────────────────
report_path = os.path.join("reports", "test_report.html")
print(f"Report path: {report_path}")
# reports/test_report.html

# ── AUTOMATION: Save screenshot path to log ───────────────────────
print("\n--- Screenshot log ---")
from datetime import datetime

screenshot_log = os.path.join("reports", "screenshots.log")

def log_screenshot(test_name, screenshot_path):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(screenshot_log, "a") as f:
        f.write(f"{timestamp} | {test_name} | {screenshot_path}\n")
    print(f"Logged screenshot: {screenshot_path}")

log_screenshot("Login Test",     "reports/login_fail_001.png")
log_screenshot("Dashboard Test", "reports/dashboard_pass_001.png")

# ── CLEANUP TEMP FILES ────────────────────────────────────────────
print("\n--- Cleanup ---")
for temp_file in ["test_results.txt", "login_test_data.csv", "config.json"]:
    if os.path.exists(temp_file):
        os.remove(temp_file)
        print(f"Removed: {temp_file}")

# ── QUESTIONS ────────────────────────────────────────────────────
"""
 Q1. What is the difference between "w" and "a" mode?
     "w" → overwrites the entire file (starts fresh)
     "a" → keeps existing content and appends to the end

 Q2. What does the `with` statement guarantee?
     Expected: file is always closed, even if an exception occurs

 Q3. What is the difference between read() and readlines()?
     read()      → returns the whole file as ONE string
     readlines() → returns a LIST where each item = one line (with \n)

 Q4. How do you check if a file exists before reading?
     Expected: os.path.exists("filename.txt")

 Q5. How do you read test data from a CSV and use it in tests?
     Expected:
     with open("data.csv") as f:
         reader = csv.DictReader(f)
         for row in reader:
             # use row['username'], row['password'] etc.
"""
