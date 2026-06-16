class footers:
    def __init__(self, page):
        self.page = page   

        #different footer options
        #web development options
        self.Web_Development = page.locator('//a[@href="https://www.tranktechnologies.com/web-development-company"]')
        self.CMS_Website_Development = page.locator('//a[@href="https://www.tranktechnologies.com/cms-website-development-company"]')
        self.ECommerce_Development = page.locator('(//a[@href="https://www.tranktechnologies.com/ecommerce-web-development-company"])[7]')
        self.Custom_Web_Portal_Development = page.locator('//a[@href="https://www.tranktechnologies.com/custom-web-portal-development-company"]')
        self.web_dev_options = [self.Web_Development,self.CMS_Website_Development,self.ECommerce_Development,self.Custom_Web_Portal_Development]


    def footer_options_click(self):
        for i in self.web_dev_options:
            i.click()
            self.page.wait_for_timeout(3000)
            self.page.go_back()
            self.page.wait_for_timeout(1000)
