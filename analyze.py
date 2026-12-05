# -*- coding: utf-8 -*-
"""UrbanPulse - 城市数据智能分析器（DoraHacks 2026 Challenge 参赛项目）

用法: python analyze.py [数据csv] [输出html]
默认读取 data/sample_city.csv，生成 report.html
"""
import csv
import os
import sys
import html
from collections import defaultdict

BASE = os.path.dirname(os.path.abspath(__file__))


def load_csv(path):
    rows = []
    with open(path, encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            rows.append(r)
    return rows


def analyze(rows):
    insights = []
    regions = []
    for r in rows:
        name = r.get("区域", "").strip()
        flow = float(r.get("交通流量", 0) or 0)
        speed = float(r.get("平均车速", 0) or 0)
        aqi = float(r.get("AQI", 0) or 0)
        events = int(r.get("事件数", 0) or 0)
        # 拥堵指数：流量高 + 车速低 -> 拥堵
        if speed > 0:
            congestion = flow / speed  # 简易拥堵指标
        else:
            congestion = flow
        level, advice = grade_congestion(congestion)
        aqi_level, aqi_advice = grade_aqi(aqi)
        regions.append({
            "name": name, "flow": flow, "speed": speed, "aqi": aqi,
            "events": events, "congestion": round(congestion, 2),
            "level": level, "advice": advice,
            "aqi_level": aqi_level, "aqi_advice": aqi_advice,
        })
    # 全局洞察
    worst = max(regions, key=lambda x: x["congestion"])
    worst_aqi = max(regions, key=lambda x: x["aqi"])
    avg_aqi = sum(x["aqi"] for x in regions) / max(1, len(regions))
    insights.append(f"拥堵最严重区域：{worst['name']}（指数 {worst['congestion']}），建议错峰或增加公交运力。")
    insights.append(f"空气质量最差区域：{worst_aqi['name']}（AQI {worst_aqi['aqi']}，{worst_aqi['aqi_level']}），敏感人群减少户外活动。")
    insights.append(f"全市平均 AQI {avg_aqi:.1f}，整体空气质量{ '良好' if avg_aqi <= 100 else '需关注'}。")
    return regions, insights


def grade_congestion(c):
    if c < 20:
        return "畅通", "路况良好，维持现状。"
    if c < 50:
        return "轻度拥堵", "建议高峰时段错峰出行。"
    if c < 100:
        return "中度拥堵", "建议增加公交班次、优化信号灯配时。"
    return "严重拥堵", "建议启动交通管制、引导绕行、推广绿色出行。"


def grade_aqi(a):
    if a <= 50:
        return "优", "空气很好，适合户外活动。"
    if a <= 100:
        return "良", "一般人群可正常活动。"
    if a <= 150:
        return "轻度污染", "敏感人群减少长时间户外活动。"
    if a <= 200:
        return "中度污染", "建议减少户外活动、佩戴口罩。"
    return "重度污染", "建议避免户外活动，加强污染源管控。"


def render(regions, insights):
    cards = []
    for x in regions:
        cards.append(f"""
      <div class="card">
        <h3>{html.escape(x['name'])}</h3>
        <div class="bar-wrap"><div class="bar" style="width:{min(100, x['congestion'])}%"></div></div>
        <p>拥堵指数 {x['congestion']}（{x['level']}）</p>
        <p>AQI {x['aqi']}（{x['aqi_level']}） · 事件 {x['events']} 起</p>
        <p class="advice">建议：{html.escape(x['advice'])}</p>
      </div>""")
    return f"""<!doctype html>
<html lang="zh"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>UrbanPulse 城市数据智能分析报告</title>
<style>
body{{font-family:-apple-system,'PingFang SC','Microsoft YaHei',sans-serif;margin:0;background:#0f172a;color:#e2e8f0;padding:24px}}
h1{{font-size:26px;margin:0 0 8px}} .sub{{color:#94a3b8;font-size:14px}}
.insight{{background:#1e293b;border-left:4px solid #38bdf8;padding:12px 16px;margin:10px 0;border-radius:8px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:14px;margin-top:18px}}
.card{{background:#1e293b;padding:16px;border-radius:12px}}
.card h3{{margin:0 0 8px;font-size:18px}}
.bar-wrap{{background:#334155;height:10px;border-radius:6px;overflow:hidden;margin:8px 0}}
.bar{{background:linear-gradient(90deg,#38bdf8,#818cf8);height:100%}}
.advice{{color:#fbbf24;font-size:13px}}
footer{{color:#64748b;font-size:12px;margin-top:24px}}
</style></head><body>
<h1>🌆 UrbanPulse 城市数据智能分析</h1>
<div class="sub">基于交通流量 / 车速 / AQI / 公共事件的 AI 洞察与优化建议</div>
<div>{"".join(f'<div class="insight">💡 {html.escape(i)}</div>' for i in insights)}</div>
<div class="grid">{''.join(cards)}</div>
<footer>UrbanPulse · Smart City AI Insights · 数据为示例演示</footer>
</body></html>"""


def main():
    data_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(BASE, "data", "sample_city.csv")
    out_path = sys.argv[2] if len(sys.argv) > 2 else os.path.join(BASE, "report.html")
    rows = load_csv(data_path)
    regions, insights = analyze(rows)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(render(regions, insights))
    print(f"OK: 分析 {len(regions)} 个区域，生成 {out_path}")
    for i in insights:
        print(" -", i)


if __name__ == "__main__":
    main()
