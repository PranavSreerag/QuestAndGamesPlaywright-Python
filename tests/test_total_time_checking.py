from pages.home_page import HomePage

def test_total_time_checking(page):
    home=HomePage(page)
    home.open()
    
    home.select_on_something("Profile")
    #home.store_value("div[class='profile-stat-card-new profile-stat-card-games profile-stat-card-clickable'] div[class='profile-stat-value-new']")
    text=home.save_shit("Games Played")
    print(text)
    #home.wait_for_load()
    
    home.get_before_time("")
    
    home.close_window()
    