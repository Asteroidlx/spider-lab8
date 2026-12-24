# -*- coding: utf-8 -*-
"""任务2：启动浏览器并访问百度首页，输出页面标题与当前 URL"""
from playwright.sync_api import sync_playwright

URL = "https://www.baidu.com/"

with sync_playwright() as p:
    # headless=False：有头模式，可以看到 Chromium 窗口
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()          # 默认上下文中的新页面
    page.goto(URL, wait_until="domcontentloaded")
    page.wait_for_timeout(800)
    print("页面标题：", page.title())
    print("当前URL：", page.url)
    browser.close()
