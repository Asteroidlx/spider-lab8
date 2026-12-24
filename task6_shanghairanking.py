# -*- coding: utf-8 -*-
"""任务6：用 Playwright 采集 2020—2026 软科中国大学排名（主榜）"""
import csv
import math
import re
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

YEARS = range(2020, 2027)
BASE_URL = "https://www.shanghairanking.cn/rankings/bcur/{year}"
DATA = Path("data")
DATA.mkdir(exist_ok=True)
ALL_CSV = DATA / "shanghairanking_2020_2026.csv"
TOP10_CSV = DATA / "shanghairanking_2026_top10.csv"
HEADER = ["年份", "排名", "学校名称", "地区", "类型", "总分"]

# 在浏览器里执行 JS：表格由 Vue 动态渲染，等表格出现并确认首行有值后取 td
ROW_JS = """() => Array.from(document.querySelectorAll('table tbody tr')).map(tr => {
  const td = tr.querySelectorAll('td');
  const cn = tr.querySelector('span.name-cn');
  return [td[0].innerText.trim(),
          (cn ? cn.innerText : td[1].innerText).trim(),
          td[2].innerText.trim(), td[3].innerText.trim(),
          td[4].innerText.trim()];
})"""


def wait_table(page):
    page.wait_for_selector("table tbody tr", timeout=60000)
    page.wait_for_function(
        "() => document.querySelectorAll('table tbody tr').length > 0", timeout=60000)


def collect_year(page, year):
    page.goto(BASE_URL.format(year=year), wait_until="domcontentloaded", timeout=60000)
    wait_table(page)
    page.wait_for_timeout(500)
    total = int(re.search(r"共\s*(\d+)\s*所学校", page.inner_text("body")).group(1))
    first = page.evaluate(ROW_JS)
    pages = math.ceil(total / max(len(first), 1))
    print(f"{year} 年：共 {total} 所学校，{pages} 页，每页 {len(first)} 条")
    rows = []
    for pno in range(1, pages + 1):
        if pno > 1:
            page.locator("li.ant-pagination-next").click()
            page.wait_for_function(
                "n => (document.querySelector('li.ant-pagination-item-active')?.innerText || '').trim() === n",
                arg=str(pno), timeout=30000)
            page.wait_for_timeout(400)
        data = page.evaluate(ROW_JS)
        rows.extend([[year] + r for r in data])
        if pno % 5 == 0 or pno == pages:
            print(f"  第 {pno}/{pages} 页：本页 {len(data)} 条，累计 {len(rows)} 条")
    print(f"{year} 年共提取 {len(rows)} 条")
    return rows


def main():
    start = time.perf_counter()
    all_rows = []
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": 1400, "height": 1000})
        for year in YEARS:
            rows = collect_year(page, year)
            all_rows.extend(rows)
            with open(DATA / f"shanghairanking_{year}.csv", "w", newline="",
                      encoding="utf-8-sig") as f:
                w = csv.writer(f)
                w.writerow(HEADER)
                w.writerows(rows)
        browser.close()

    with open(ALL_CSV, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(HEADER)
        w.writerows(all_rows)

    top10 = [r for r in all_rows if r[0] == 2026][:10]
    with open(TOP10_CSV, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(HEADER)
        w.writerows(top10)

    print("合计采集：", len(all_rows), "条")
    print("2026 软科中国大学排名（主榜）前 10 名：")
    print("排名\t学校名称\t地区\t类型\t总分")
    for r in top10:
        print("\t".join(str(x) for x in r[1:]))
    print("已保存：", ALL_CSV, "、", TOP10_CSV)
    print(f"运行耗时：{time.perf_counter() - start:.1f} 秒")


if __name__ == "__main__":
    main()
