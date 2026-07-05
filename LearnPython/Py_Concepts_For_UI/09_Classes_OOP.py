# ================================================================
#  CONCEPT 09 — CLASSES & OOP
#  Why in UI Automation: Page Object Model (POM)
#  Each web page → one class with its selectors + actions
# ================================================================

# ── WHY OOP IN AUTOMATION? ───────────────────────────────────────
# Without OOP: selectors and actions scattered everywhere
# With OOP (POM): each page = 1 class = organised, reusable, easy to maintain

# ── BASIC CLASS STRUCTURE ────────────────────────────────────────
class Dog:
    # __init__ = constructor — runs automatically when object is created
    def __init__(self, name, breed):
        # self.x = "instance attribute" — belongs to each object
        self.name  = name
        self.breed = breed

    # Method = function inside a class
    def bark(self):
        print(f"{self.name} says: Woof!")

    def info(self):
        print(f"Name: {self.name}, Breed: {self.breed}")

# Create objects (instances)
dog1 = Dog("Rex",   "Labrador")
dog2 = Dog("Buddy", "Poodle")

dog1.bark()    # Rex says: Woof!
dog2.bark()    # Buddy says: Woof!

dog1.info()    # Name: Rex,   Breed: Labrador
dog2.info()    # Name: Buddy, Breed: Poodle

# Each object is independent
print(dog1.name)   # Rex
print(dog2.name)   # Buddy

# ── CLASS vs OBJECT ──────────────────────────────────────────────
# Class  = Blueprint / Template  (like a form)
# Object = Instance / Real thing (like a filled-in form)

# ── CLASS ATTRIBUTES (shared by ALL instances) ────────────────────
class Browser:
    default_timeout = 30000     # class attribute — shared

    def __init__(self, name):
        self.name = name        # instance attribute — unique per object

    def launch(self):
        print(f"Launching {self.name} with timeout={self.default_timeout}ms")

b1 = Browser("chromium")
b2 = Browser("firefox")

b1.launch()   # Launching chromium with timeout=30000ms
b2.launch()   # Launching firefox with timeout=30000ms

Browser.default_timeout = 60000    # change class attribute
b1.launch()   # Launching chromium with timeout=60000ms

# ── INHERITANCE — child class gets parent's attributes & methods ──
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print(f"{self.name} makes a sound")

class Cat(Animal):              # Cat inherits from Animal
    def speak(self):            # OVERRIDE parent method
        print(f"{self.name} says: Meow!")

class Duck(Animal):
    def speak(self):
        print(f"{self.name} says: Quack!")

    def swim(self):             # NEW method in child only
        print(f"{self.name} is swimming")

cat  = Cat("Whiskers")
duck = Duck("Donald")

cat.speak()    # Whiskers says: Meow!
duck.speak()   # Donald says: Quack!
duck.swim()    # Donald is swimming

# ── super() — call parent class method ────────────────────────────
class Vehicle:
    def __init__(self, brand, speed):
        self.brand = brand
        self.speed = speed

    def info(self):
        print(f"Brand: {self.brand}, Speed: {self.speed}km/h")

class ElectricCar(Vehicle):
    def __init__(self, brand, speed, battery):
        super().__init__(brand, speed)    # call Vehicle.__init__
        self.battery = battery            # add extra attribute

    def info(self):
        super().info()                    # call parent info()
        print(f"Battery: {self.battery}kWh")

car = ElectricCar("Tesla", 250, 100)
car.info()
# Brand: Tesla, Speed: 250km/h
# Battery: 100kWh

# ── PAGE OBJECT MODEL (POM) — Real Automation Pattern ────────────

class BasePage:
    """Parent class for all page objects."""
    def __init__(self, page, base_url):
        self.page     = page        # Playwright page object (simulated)
        self.base_url = base_url

    def navigate(self, path=""):
        url = f"{self.base_url}/{path}".rstrip("/")
        print(f"[Navigate] {url}")

    def click(self, selector):
        print(f"[Click]    {selector}")

    def fill(self, selector, value):
        print(f"[Fill]     {selector} ← '{value}'")

    def get_text(self, selector):
        # Simulated — in real code: return self.page.text_content(selector)
        return f"Text of {selector}"

    def is_visible(self, selector):
        # Simulated
        return True


class LoginPage(BasePage):
    # Store selectors as class attributes — easy to update
    URL_PATH   = "login"
    USERNAME   = "#username"
    PASSWORD   = "#password"
    SUBMIT     = "#submit-btn"
    ERROR_MSG  = ".error-message"

    def __init__(self, page, base_url):
        super().__init__(page, base_url)

    def open(self):
        self.navigate(self.URL_PATH)

    def enter_username(self, value):
        self.fill(self.USERNAME, value)

    def enter_password(self, value):
        self.fill(self.PASSWORD, value)

    def click_submit(self):
        self.click(self.SUBMIT)

    def get_error(self):
        return self.get_text(self.ERROR_MSG)

    def login(self, username, password):
        """Full login flow."""
        self.open()
        self.enter_username(username)
        self.enter_password(password)
        self.click_submit()


class DashboardPage(BasePage):
    URL_PATH    = "dashboard"
    WELCOME_MSG = ".welcome-message"
    LOGOUT_BTN  = "#logout"
    USER_MENU   = "#user-menu"

    def open(self):
        self.navigate(self.URL_PATH)

    def get_welcome_text(self):
        return self.get_text(self.WELCOME_MSG)

    def logout(self):
        self.click(self.LOGOUT_BTN)
        print("[Action]   Logged out")

    def is_loaded(self):
        return self.is_visible(self.WELCOME_MSG)


# ── Using the POM classes ─────────────────────────────────────────
print("\n--- Page Object Model Demo ---")

page     = None                            # in real code: playwright page
BASE_URL = "https://example.com"

login_page     = LoginPage(page, BASE_URL)
dashboard_page = DashboardPage(page, BASE_URL)

# Test: valid login
print("\n[Test] Valid Login")
login_page.login("admin", "pass123")
print(f"Dashboard loaded: {dashboard_page.is_loaded()}")
dashboard_page.get_welcome_text()
dashboard_page.logout()

# Output:
# [Test] Valid Login
# [Navigate] https://example.com/login
# [Fill]     #username ← 'admin'
# [Fill]     #password ← 'pass123'
# [Click]    #submit-btn
# Dashboard loaded: True
# [Action]   Logged out

# ── __str__ and __repr__ — string representation ──────────────────
class TestResult:
    def __init__(self, name, status, duration):
        self.name     = name
        self.status   = status
        self.duration = duration

    def __str__(self):
        return f"[{self.status}] {self.name} ({self.duration}s)"

    def __repr__(self):
        return f"TestResult(name={self.name!r}, status={self.status!r})"

r1 = TestResult("Login Test", "PASS", 1.23)
print(r1)         # [PASS] Login Test (1.23s)       ← __str__
print(repr(r1))   # TestResult(name='Login Test', status='PASS')

# ── QUESTIONS ────────────────────────────────────────────────────
"""
 Q1. What is __init__? What is self?
     __init__ = constructor, called when object is created
     self     = reference to the current instance

 Q2. What is the difference between class attribute and instance attribute?
     Class attr    → shared by ALL instances (Browser.default_timeout)
     Instance attr → unique per object (self.name)

 Q3. What is inheritance? Write a child class MobileLoginPage
     that inherits LoginPage and adds a biometric() method.

 Q4. What does super().__init__() do?
     Expected: calls the parent class __init__ so its attributes are set

 Q5. What is the Page Object Model (POM)?
     Expected: Design pattern — one class per page,
     selectors as class attributes, actions as methods.
     Makes tests readable, maintainable and DRY.
"""
