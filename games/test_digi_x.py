from pages.home_page import HomePage
#from base.base_test import BaseTest

def test_digi_x(page):
    
    
    
    home=HomePage(page)
    home.open()
    
    #home.scroll_down()
    home.select_on_something("Games")
    home.select_something("body > div:nth-child(2) > div:nth-child(1) > div:nth-child(1) > div:nth-child(2) > section:nth-child(4) > div:nth-child(1) > div:nth-child(10) > div:nth-child(2)")
    home.wait_for_load()