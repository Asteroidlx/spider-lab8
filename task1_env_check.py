# -*- coding: utf-8 -*-
"""任务1：Playwright 安装与浏览器内核检查"""
import importlib.metadata
import sys

from playwright.sync_api import sync_playwright

print("Python 版本：", sys.version.split()[0])
print("playwright 版本：", importlib.metadata.version("playwright"))

with sync_playwright() as p:
    print("Chromium 可执行文件：", p.chromium.executable_path)
    browser = p.chromium.launch(headless=True)
    print("Chromium 版本：", browser.version)
    browser.close()
