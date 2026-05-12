from pages.home_page import HomePage
#from base.base_test import BaseTest

def test_coobex(page):
    
    
    
    home=HomePage(page)
    home.open()
    
    #home.scroll_down()
    home.select_on_something("Games")
    home.select_something("body > div:nth-child(2) > div:nth-child(1) > div:nth-child(1) > div:nth-child(2) > section:nth-child(4) > div:nth-child(1) > div:nth-child(14) > div:nth-child(2)")
    #home.select_on_something("Start")
    #home.select_on_something("button[title='Exit game']")
    #home.select_on_something("button[class='swal2-confirm swal2-styled']")
    
    home.wait_for_load()