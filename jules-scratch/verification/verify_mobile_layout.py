from playwright.sync_api import sync_playwright

def verify_layout():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Set a mobile viewport. iPhone SE size.
        page.set_viewport_size({"width": 375, "height": 667})
        page.goto("http://localhost:3500")

        # Find the input and button.
        codename_input = page.get_by_placeholder("ENTER YOUR CODENAME")
        submit_button = page.get_by_role("button", name="INITIATE CONNECTION")

        # Enter a codename and click the button.
        codename_input.fill("jules-the-agent")
        submit_button.click()

        # Wait for the main game board to be visible.
        game_board = page.locator(".game-board")
        game_board.wait_for(state="visible", timeout=10000)

        # Take a screenshot.
        page.screenshot(path="jules-scratch/verification/verification.png")

        browser.close()

if __name__ == "__main__":
    verify_layout()
