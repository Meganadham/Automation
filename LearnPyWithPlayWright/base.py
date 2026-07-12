# ================================================================
# PLAYWRIGHT YOUTUBE SEARCH BOT
# Purpose: Automate YouTube search using Playwright
# ================================================================

# LINE 1: Import sync_playwright function from playwright.sync_api module
#         sync_api = synchronous mode (step by step, not parallel)
#         sync_playwright = the function that starts the Playwright engine
from playwright.sync_api import Page, sync_playwright


# LINE 2: Store the target website URL in a constant variable
#         Using UPPERCASE means this is a constant (should not change)
#         Easy to modify if we want to test different websites
URL = "https://www.youtube.com/"

# LINE 3: Store the search keyword in a constant variable
#         This is what we will type in the YouTube search box
SEARCH_TEXT = "new"


# LINE 4: Define main() function that contains all automation steps
#         -> None = function returns nothing (just executes steps)
def main() -> None:
	
	# LINE 5: Start Playwright session using context manager (with)
	#         with = automatically cleanup when block ends
	#         p = Playwright object (remote control for browsers)
	#         This line STARTS the Playwright engine
	with sync_playwright() as pw:
		
		# LINE 6: Launch Chromium browser with visible window
		#         p.chromium = access to Chromium browser engine
		#         .launch() = start the browser process
		#         headless=False = show browser window on screen
		#         browser = the browser instance object
		browser = pw.chromium.launch(headless=False)
		
		# LINE 7: Create a new tab/page inside the browser
		#         page = the tab where we interact with website content
		#         We use 'page' for all actions: click, type, navigate, etc.
		page: Page = browser.new_page()

		# LINE 8: Navigate to YouTube URL and wait for page load
		#         page.goto() = open the URL
		#         wait_until="domcontentloaded" = wait until HTML is ready
		#         (does NOT wait for images/videos to load)
		page.goto(URL, wait_until="domcontentloaded")

		# LINE 9: Find the search box element on the page
		#         page.get_by_placeholder() = find element by placeholder text
		#         "Search" = the placeholder text visible in search box
		#         search_box = locator/reference to the search input field
		search_box = page.get_by_placeholder("Search")

		# LINE 10: Click on the search box to focus it
		#          .click() = simulate user clicking with mouse
		#          This gives focus to/ the input field
		search_box.click()

		# LINE 11: Type the search keyword into the search box
		#          search_box.fill() = clear field and type text
		#          SEARCH_TEXT = the variable containing "new"
		search_box.fill(SEARCH_TEXT)
		
		# LINE 12: Press Enter key to submit the search
		#          .press("Enter") = simulate pressing keyboard key
		#          This triggers the YouTube search (same as clicking Search button)
		search_box.press("Enter")

		page.wait_for_timeout(5000)

		page.get_by_role("link", name="Home").first.click()

		# LINE 13: Wait 3 seconds before closing browser
		#          page.wait_for_timeout(3000) = pause execution for 3000 ms
		#          3000 = milliseconds (3 seconds)
		#          This lets you see the search results on screen
		#          Note: In real tests, avoid this - use explicit waits instead
		page.wait_for_timeout(5000)

		
        # page.get_by_role("link", name="Home").first.click()
		# LINE 14: Close the browser and end session
		#          browser.close() = terminate browser process
		#          Frees memory and closes all tabs/windows
		browser.close()


# LINE 15: Entry point - only run main() if file is executed directly
#          if __name__ == "__main__": = check if this file is the main script
#          True when: python3 base.py (executed directly)
#          False when: another file imports this file (imported as module)
#          This prevents main() from running during import
if __name__ == "__main__":
	# LINE 16: Execute the main() function
	#          All automation steps are now running
	main()
