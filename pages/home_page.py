from base.base_test import BaseTest

class HomePage(BaseTest):
    def __init__(self, page):
        super().__init__(page)

    def open(self):
        self.open_home()

    def verify_loaded(self):
        return "home" in self.get_url()
    
    def select_something(self,selector: str):
        self.page.locator(selector).click()