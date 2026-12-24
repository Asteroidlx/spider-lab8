# 大数据采集与处理 · 实践7 Playwright 实践（一）——基础操作

本目录是《大数据采集与处理》实践7 的完整工程：用 Python + Playwright 完成浏览器启动、页面访问、无头/有头模式对比、整页与元素截图、浏览器上下文隔离、以及 2020—2026 软科中国大学排名采集六个任务。

- 课程：大数据采集与处理
- 姓名：吴林轩　学号：112404150218　班级：软件1242
- GitHub：<https://github.com/Asteroidlx/spider-lab8>

## 运行环境

| 项目 | 版本 / 路径 |
|---|---|
| 操作系统 | Windows 11 |
| Python | 3.14.4（64 位） |
| Playwright | 1.61.0（同步 API `sync_playwright`） |
| Pillow | 12.2.0（任务3 截图） |
| Chromium | 149.0.7827.55（Playwright chromium-1228） |

## 目录结构

```
spider_lab8/
├─ task1_env_check.py            任务1：环境与内核检查
├─ task2_open_page.py            任务2：启动浏览器访问百度
├─ task3_mode_compare.py         任务3：无头 / 有头模式对比
├─ task4_screenshot_info.py      任务4：页面信息、整页与元素截图
├─ task5_context_isolation.py    任务5：浏览器上下文隔离
├─ task6_shanghairanking.py      任务6：软科 2020—2026 排名采集
├─ requirements.txt
├─ run_all.py                    一次运行全部任务并写日志
├─ data/                         采集结果 CSV
├─ logs/                         各任务控制台输出
└─ screenshots/                  任务3 / 任务4 截图
```

## 快速开始

```powershell
cd spider_lab8
python -m pip install -r requirements.txt
python -m playwright install chromium
python task1_env_check.py
python task2_open_page.py
python task3_mode_compare.py
python task4_screenshot_info.py
python task5_context_isolation.py
python task6_shanghairanking.py
```

也可以执行 `python run_all.py`（或 `python run_all.py 2` 只跑任务2）一次完成并刷新 `logs/`。
若 `python` 指向 Windows Store 占位程序，请改用真实 Python 路径（本机为
`C:\Users\19737\AppData\Local\Python\pythoncore-3.14-64\python.exe`）或把该目录放到 PATH 前面。

## 六个任务与结果

| 任务 | 脚本 | 关键结果 |
|---|---|---|
| 1 安装与检查 | `task1_env_check.py` | Python 3.14.4、Playwright 1.61.0、Chromium 149.0.7827.55 可用 |
| 2 浏览器与页面 | `task2_open_page.py` | 标题「百度一下，你就知道」，URL `https://www.baidu.com/` |
| 3 模式对比 | `task3_mode_compare.py` | 无头无窗口 2.16 s；有头显示窗口 3.02 s；标题和 URL 相同 |
| 4 截图与信息 | `task4_screenshot_info.py` | 源码长度 715609；保存 `screenshots/baidu_full.png`、`baidu_btn.png` |
| 5 上下文隔离 | `task5_context_isolation.py` | ctx1 有 `user=zhangsan`，ctx2 没有；两上下文的 Cookie 互不可见 |
| 6 软科排名 | `task6_shanghairanking.py` | 2020—2026 共 4102 条，逐年条数与页面显示学校数一致 |

> 注：百度已改版，参考书中的 `#chat-submit-button` 现在命中 0 次，代码改用实际提交按钮 `#ci-submit-button`（命中 1 次）。

## 任务6 数据

`data/` 下包含 2020—2026 各年的 `shanghairanking_{year}.csv`、合并表 `shanghairanking_2020_2026.csv`（4102 条）以及 `shanghairanking_2026_top10.csv`。

字段：`年份, 排名, 学校名称, 地区, 类型, 总分`（UTF-8-SIG，Excel 可直接打开）

| 年份 | 条数 | | 年份 | 条数 |
|---|---:|---|---|---:|
| 2020 | 567 | | 2024 | 594 |
| 2021 | 582 | | 2025 | 589 |
| 2022 | 590 | | 2026 | 590 |
| 2023 | 590 | | **合计** | **4102** |

2026 主榜前 10：清华大学 1087.1、北京大学 1036.3、浙江大学 895.6、上海交通大学 894.2、复旦大学 792.4、南京大学 708.5、中国科学技术大学 653.1、武汉大学 638.7、华中科技大学 638.0、西安交通大学 620.8。

说明：2025、2026 年排名为「500+」的学校（分别 89、90 条）官方页面未给出总分，CSV 中保留空字符串。采集时间为 2026-12-24。

## 主要内容速览

- `with sync_playwright() as p:` 是同步 API 的上下文入口；对象层级 `Playwright → BrowserType → Browser → BrowserContext → Page`。
- `p.chromium.launch(headless=True/False)`：无头 / 有头模式。
- `page.goto(url)`、`page.title()`、`page.url`、`page.content()`。
- `page.screenshot(path=..., full_page=True)` 整页截图；`locator.screenshot(...)` 元素截图；截图前用 `count()` 确认选择器命中。
- `page.wait_for_selector()`、`page.wait_for_function()`、`page.wait_for_load_state("networkidle")` 等待动态渲染；翻页等 `li.ant-pagination-item-active` 的页码变化。
- `browser.new_context()` 新建相互隔离的浏览器上下文（Cookie、localStorage、缓存等不共享）。
