# -*- coding: utf-8 -*-
"""任务4：页面截图与页面信息获取"""
from pathlib import Path

from playwright.sync_api import sync_playwright

SHOTS = Path("screenshots")
SHOTS.mkdir(exist_ok=True)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1366, "height": 900})
    page.goto("https://www.baidu.com", wait_until="domcontentloaded")
    page.wait_for_load_state("networkidle")

    print("页面标题：", page.title())
    print("当前URL：", page.url)
    print("页面源码长度：", len(page.content()))

    # 整页截图：full_page=True 会把滚动区域也截进来
    page.screenshot(path=str(SHOTS / "baidu_full.png"), full_page=True)
    print("整页截图已保存：screenshots/baidu_full.png")

    # 元素截图前先用 count() 确认选择器是否命中
    btn = page.locator("#chat-submit-button")
    print("选择器 #chat-submit-button 命中数量：", btn.count())
    if btn.count() == 0:
        # 百度首页改版：当前提交按钮的 id 是 ci-submit-button
        btn = page.locator("#ci-submit-button")
        print("改用当前选择器 #ci-submit-button 命中数量：", btn.count())
    if btn.count():
        btn.screenshot(path=str(SHOTS / "baidu_btn.png"))
        print("元素截图已保存：screenshots/baidu_btn.png")

    browser.close()
