import scrapy
import os
from dotenv import load_dotenv

from scrapy_playwright.page import PageMethod

load_dotenv()

class SAPowerNetworkSpider(scrapy.Spider):
    name = "sapn"
    user = os.environ.get("USER")
    password = os.environ.get("PASSWORD")

    custom_settings = {
        "TWISTED_REACTOR": "twisted.internet.asyncioreactor.AsyncioSelectorReactor",
        "DOWNLOAD_HANDLERS": {
            "https": "scrapy_playwright.handler.ScrapyPlaywrightDownloadHandler",
            "http": "scrapy_playwright.handler.ScrapyPlaywrightDownloadHandler",
        },
        "LOG_LEVEL": "INFO",
    }

    def start_requests(self):
        yield scrapy.Request(
            "https://customer.portal.sapowernetworks.com.au/meterdata/",
            meta={
                "playwright": True,
                "playwright_page_methods": [
                    PageMethod("wait_for_load_state", "networkidle"),
                    PageMethod(
                        "fill",
                        "input[name='loginPage:SiteTemplate:siteLogin:loginComponent:loginForm:username']",
                        self.user,
                    ),
                    PageMethod(
                        "fill",
                        "input[name='loginPage:SiteTemplate:siteLogin:loginComponent:loginForm:password']",
                        self.password,
                    ),
                    PageMethod("click", "button[type='submit']"),
                    PageMethod("screenshot", path="example.png", full_page=True),
                ],
            },
        )

    login_url = "https://customer.portal.sapowernetworks.com.au/meterdata/CADAccountPage?refURL=http%3A%2F%2Fcustomer.portal.sapowernetworks.com.au%2Fmeterdata%2F"
    start_url = "https://customer.portal.sapowernetworks.com.au/meterdata/apexremote"
    referrer = "https://customer.portal.sapowernetworks.com.au/meterdata/apex/cadenergydashboard"
    nmi = ""

    def parse(self, response, **kwargs):
        # page: Page = response.meta["playwright_page"]
        print(response.text)

        # 'response' contains the page as seen by the browser
        return {"url": response.url}

    def getMeterData(self):
        headers
        payload = {
            "action": "CADEnergyDashboardController",
            "method": "getMeterData",
            "data": [
                "20011638736",
                "SAPN",
                "Mon, 13 Jan 2025 13:30:00 GMT",
                "Sun, 19 Jan 2025 23:29:59 GMT",
                1,
            ],
            "type": "rpc",
            "tid": 4,
            "ctx": {
                "csrf": "VmpFPSxNakF5TlMwd01TMHlNbFF3TkRveU5EbzBOUzQxTWpOYSxVUnZTVUMzT0ZVR3JpUDRIbktiY3Nha2dHcnp6dUdlVEFtME5DNmJPcDNJPSxOMlJtTWpOaw==",
                "vid": "06628000004kHTx",
                "ns": "",
                "ver": 33,
                "authorization": "eyJub25jZSI6InNPVzRxWnl4ZUNWZkdFS3l2R0ZzZW1DdnFPeDQycDZiaDMxTTJNY0pLZGNcdTAwM2QiLCJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiIsImtpZCI6IntcInRcIjpcIjAwRDI4MDAwMDAxUUpheVwiLFwidlwiOlwiMDJHMEkwMDAwMDBoNEdHXCIsXCJhXCI6XCJ2ZnJlbW90aW5nc2lnbmluZ2tleVwiLFwidVwiOlwiMDA1T2EwMDAwMDBSMXJGXCJ9IiwiY3JpdCI6WyJpYXQiXSwiaWF0IjoxNzM3MjYwNjg1NTI1LCJleHAiOjB9.Q2lsRFFVUkZibVZ5WjNsRVlYTm9ZbTloY21SRGIyNTBjbTlzYkdWeUxtZGxkRTFsZEdWeVJHRjBZUT09.WBlyzZjnUWqfLECrB36RO4adBr8Xko4fl2BpwPvCY5I=",
            },
        }
        return requests.post(self.base, json=payload)

    def getNmiAssignments(self):
        pass
