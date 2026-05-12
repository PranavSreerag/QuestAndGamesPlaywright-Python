from multiprocessing import context
from pages.home_page import HomePage

def test_twitter_login(page):
    home = HomePage(page)

    home.open()
    home.select_on_something("Quests")
    home.scroll_down()
    home.scroll_down()
    home.select_on_something("Account Sync MissionLink your X (Twitter) account. Complete syncing your account and get rewarded wi")
    #home.select_on_something("Link")
    
    with page.expect_popup() as popup_info:
        page.locator("//button[@class='quest-claim-reward-btn ']").click()
        
    popup=popup_info.value
    
    popup.wait_for_load_state()
    popup.locator("/html[1]/body[1]/div[1]/div[1]/div[1]/div[1]/main[1]/div[1]/div[1]/div[2]/div[1]/div[1]/a[1]/div[1]").click()
    #print(popup.title())
    
    
    

    #home.select_on_something("button")
    
    '''
    page.locator("button[aria-label='Quests'] div[class='bottom-nav-icon']").click()
    page.wait_for_timeout(4000)
    
    page.mouse.wheel(0,900)
    
    page.locator("body > div:nth-child(2) > div:nth-child(1) > div:nth-child(1) > div:nth-child(2) > section:nth-child(6) > div:nth-child(1) > div:nth-child(1) > div:nth-child(2) > div:nth-child(1) > div:nth-child(2)").click()
    page.locator(".quest-claim-reward-btn").click()
    #page.get_by_role("link").click()
    
    # Get all pages (tabs/windows)
    pages = context.pages

    # Switch to new page (when clicking link that opens new tab)
    with context.expect_page() as new_page_info:
        page.click("a[target='_blank']")  # Click that opens new tab
    new_page = new_page_info.value
    new_page.wait_for_load_state()
    new_page.click("link")

    # Get current page
    current_page = context.pages[0]

    # Get most recently created page
    newest_page = context.pages[-1]
    
    '''

    home.wait_for_load()

    #page.locator("/html[1]/body[1]/div[2]/nav[1]/button[4]/div[1]/*[name()='svg'][1]").click()

    #assert home.verify_loaded()