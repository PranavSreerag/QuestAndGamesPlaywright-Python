from playwright.sync_api import sync_playwright

def save_login():

    with sync_playwright() as p:

        # 📱 Mobile device setup
        iphone = p.devices["iPhone 13"]

        # 🚀 Launch browser
        browser = p.chromium.launch(
            headless=False,
            slow_mo=300
        )

        # 🌐 Create mobile context
        context = browser.new_context(
            **iphone
        )

        # 📄 Open page
        page = context.new_page()

        # 👉 Open your webapp
        page.goto(
            "https://quega-staging.ashontech.in/home",
            wait_until="networkidle"
        )

        print("\n===================================")
        print("👉 LOGIN MANUALLY")
        print("Google / X / Telegram / Discord")
        print("===================================\n")

        # ⏳ Wait until login completes
        # Change this selector to something visible AFTER login
        page.wait_for_selector(
            "text=Quests",
            timeout=120000
        )

        print("✅ Login detected")

        # 💾 Save session
        context.storage_state(path="state.json")

        print("✅ Session saved successfully")

        # Keep browser open briefly
        page.wait_for_timeout(3000)

        browser.close()


if __name__ == "__main__":
    save_login()