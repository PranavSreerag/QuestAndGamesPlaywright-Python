#from playwright.sync_api import sync_playwright
'''
def save_login():
    with sync_playwright() as p:
        iphone = p.devices["iPhone 13"]

        browser = p.chromium.launch(headless=False)
        context = browser.new_context(**iphone)

        page = context.new_page()
        page.goto("https://quega-staging.ashontech.in/home")

        print("👉 Login manually now...")
        page.wait_for_timeout(70000)  # 30 sec to login

        context.storage_state(path="state.json")

        browser.close()


if __name__ == "__main__":
    save_login()'''