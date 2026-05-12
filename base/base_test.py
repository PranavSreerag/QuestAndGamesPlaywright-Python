class BaseTest:
    def __init__(self, page):
        self.page = page

    def open_home(self):
        self.page.goto("https://quega-staging.ashontech.in/home")

    def wait_for_load(self):
        self.page.wait_for_load_state("networkidle")

    def click(self, selector):
        self.page.locator(selector).click()
        
    def scroll_down(self,pixels=1000):
        self.page.mouse.wheel(0,pixels)
        
    def scroll_up(self,pixels=1000):
        self.page.mouse.wheel(0,-pixels)

    def fill(self, selector, value):
        self.page.locator(selector).fill(value)

    def get_url(self):
        return self.page.url
    
    def select_on_something(self,value):
        return self.page.get_by_text(f"{value}").click()
        
    def store_value(self,value):
        locator=self.page.locator(value)
        locator.wait_for()
        val= locator.inner_text()
        return val
    
    def close_window(self):
        self.page.close()
        
    def save_shit(self, value):

        locator = self.page.locator(value)

        locator.wait_for()

        x = locator.inner_text()

        return x
    
    def get_before_time(self, selector):

        before_time = self.get_text(selector)

        print("⏱️ BEFORE TIME:", before_time)

        return before_time
    
    
    
    def get_after_time(self, selector):

        after_time = self.get_text(selector)

        print("⏱️ AFTER TIME:", after_time)

        return after_time



    def assert_time_updated(self, before, after):

        assert after != before, \
            f"❌ Time did not update. Before: {before}, After: {after}"

        print("✅ Time updated successfully")
