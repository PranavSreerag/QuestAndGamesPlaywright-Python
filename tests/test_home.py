from pages.home_page import HomePage

def test_home(page):
    home = HomePage(page)

    home.open()
    

    #home.select_on_something("button")
    '''
    page.locator("button[aria-label='Quests'] div[class='bottom-nav-icon']").click()
    page.wait_for_timeout(4000)
    
    page.mouse.wheel(0,900)
    
    page.locator("body > div:nth-child(2) > div:nth-child(1) > div:nth-child(1) > div:nth-child(2) > section:nth-child(6) > div:nth-child(1) > div:nth-child(1) > div:nth-child(2) > div:nth-child(1) > div:nth-child(2)").click()
    page.locator(".quest-claim-reward-btn").click()
    '''
    
    
    home.wait_for_load()

    #page.locator("/html[1]/body[1]/div[2]/nav[1]/button[4]/div[1]/*[name()='svg'][1]").click()

    #assert home.verify_loaded()
    