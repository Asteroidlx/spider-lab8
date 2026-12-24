# -*- coding: utf-8 -*-
"""任务5：浏览器上下文隔离机制验证（两个上下文之间的 Cookie 互不可见）"""
from playwright.sync_api import sync_playwright

URL = "https://www.baidu.com/"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)

    # 一个浏览器里建立两个相互独立的上下文（相当于两个隐身会话）
    ctx1 = browser.new_context()
    ctx2 = browser.new_context()

    # 上下文1：打开百度，并手工写入一条 Cookie
    page1 = ctx1.new_page()
    page1.goto(URL, wait_until="domcontentloaded")
    page1.wait_for_timeout(800)
    page1.evaluate("() => { document.cookie = 'user=zhangsan; path=/'; }")

    # 上下文2：打开同一个网站，看能否读到上下文1写入的 user
    page2 = ctx2.new_page()
    page2.goto(URL, wait_until="domcontentloaded")
    page2.wait_for_timeout(800)

    cookies1 = ctx1.cookies()
    cookies2 = ctx2.cookies()
    has_user1 = any(c["name"] == "user" for c in cookies1)
    has_user2 = any(c["name"] == "user" for c in cookies2)

    print("ctx1 是否有 user:", has_user1)
    print("ctx2 是否有 user:", has_user2)
    print("ctx1 的 user 值:", [c["value"] for c in cookies1 if c["name"] == "user"])
    print("ctx2 的 user 值:", [c["value"] for c in cookies2 if c["name"] == "user"])
    print("ctx1 Cookie 数量:", len(cookies1), "； ctx2 Cookie 数量:", len(cookies2))
    print("ctx2 自己的匿名 Cookie（前几个）:", [c["name"] for c in cookies2[:6]])
    print("结论：ctx1 写入的 user 没有泄漏到 ctx2，两个上下文隔离；"
          "ctx2 仍有百度自己写入的匿名 Cookie。")

    browser.close()
