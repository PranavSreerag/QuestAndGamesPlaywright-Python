from pages.home_page import HomePage

def test_katana_cut(page):
    home=HomePage(page)
    home.open()
    home.select_on_something("Games")
    home.select_on_something("Katana Cut")
    home.select_on_something(".game-start-btn")
    home.wait_for_load()