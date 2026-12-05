# UrbanPulse · 城市数据智能分析器


> DoraHacks Hackathon 2026 Challenge 参赛项目
> 主题：Smart City · AI & Machine Learning


UrbanPulse 把城市公开数据（交通流量、平均车速、空气质量 AQI、公共事件）转化为可读的 AI 洞察与可执行的优化建议。


## 功能
- **拥堵评级**：基于流量/车速的拥堵指数，输出 畅通/轻度/中度/严重 四级，并给对应建议。
- **空气健康提示**：按 AQI 分档，提示敏感人群风险。
- **全局洞察**：自动定位拥堵最严重、空气质量最差区域，并给出行动建议。
- **报告面板**：生成单文件 HTML 仪表盘（自带图表，无外部依赖，手机可看）。


## 运行
```bash
python analyze.py [数据.csv] [输出.html]
# 默认读取 data/sample_city.csv，生成 report.html
```


## 数据格式（CSV）
```
区域,交通流量,平均车速,AQI,事件数
市中心,4200,18,95,6
```


## 技术栈
Python 3（仅标准库 csv/html/os）+ 静态 HTML/CSS。


## 演示
`report.html` 为一份示例城市生成的报告。



## 关联
- 爱发电数字商品店：https://afdian.com/a/aigoods
