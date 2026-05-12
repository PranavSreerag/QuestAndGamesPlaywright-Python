from pages.home_page import HomePage

def test_snakes_and_ladders(page):
    home=HomePage(page)
    home.open()
    home.select_on_something("Games")
    home.select_on_something("body > div:nth-child(2) > div:nth-child(1) > div:nth-child(1) > div:nth-child(2) > section:nth-child(4) > div:nth-child(1) > div:nth-child(35) > div:nth-child(2)")
    home.select_on_something(".game-start-btn")
    home.wait_for_load()