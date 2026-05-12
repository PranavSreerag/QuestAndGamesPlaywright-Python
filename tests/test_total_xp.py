from pages.home_page import HomePage

def test_total_xp(page):
    home=HomePage(page)
    home.open()
    home.select_on_something
    
    home.wait_for_load()