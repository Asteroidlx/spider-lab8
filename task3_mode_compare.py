# -*- coding: utf-8 -*-
"""任务3：无头模式与有头模式运行对比"""
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

URL = "https://www.baidu.com/"
SHOTS = Path("screenshots")
SHOTS.mkdir(exist_ok=True)


def visit(headless, shot=None):
    """按指定模式启动 Chromium，访问百度并返回 (标题, URL, 耗时秒)"""
    start = time.perf_counter()
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=headless)
        page = browser.new_page(viewport={"width": 1280, "height": 720})
        page.goto(URL, wait_until="domcontentloaded")
        page.wait_for_timeout(1000)
        title, url = page.title(), page.url
        if shot:
            from PIL import ImageGrab
            ImageGrab.grab().save(shot)      # 抓取桌面，证明有头模式弹出了窗口
        browser.close()
    return title, url, time.perf_counter() - start


for headless in (True, False):
    shot = str(SHOTS / "headed_window.png") if not headless else None
    title, url, cost = visit(headless, shot)
    mode = "无头模式" if headless else "有头模式"
    print(f"[{mode}] headless={headless}")
    print("  窗口：", "无窗口，后台静默运行" if headless else "显示 Chromium 浏览器窗口")
    print("  页面标题：", title)
    print("  当前URL：", url)
    print(f"  耗时：{cost:.2f} 秒")
