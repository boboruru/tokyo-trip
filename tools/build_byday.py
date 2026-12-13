"""從 index.html 組出「依天分」版 by-day.html。
兩版共用同一份程式與資料，差別只在 index.html 裡的開關 `var BYDAY=false;`。
用法：python tools/build_byday.py   （在專案根目錄執行；改完 index.html 後重跑）
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
src = (ROOT / "index.html").read_text(encoding="utf-8")

SWAPS = [
    ("var BYDAY=false;", "var BYDAY=true;"),
    ("<title>東京趴趴走 1/28–2/5</title>", "<title>東京趴趴走（依天分）1/28–2/5</title>"),
    ("東京 9 天旅遊行程手機網頁，手帳風插畫。可依天查看每日行程時間軸與地圖",
     "東京 9 天旅遊行程手機網頁（依天分頁版），手帳風插畫。每天一頁，集中當天行程時間軸、地圖、美食、購物與訂票"),
]
out = src
for a, b in SWAPS:
    if out.count(a) != 1:
        raise SystemExit(f"index.html 找不到（或不只一處）：{a}")
    out = out.replace(a, b)

(ROOT / "by-day.html").write_text(out, encoding="utf-8", newline="\n")
print("by-day.html", len(out.encode()) // 1024, "KB")
