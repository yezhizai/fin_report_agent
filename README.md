fin_report_agent/
├── agents/
│   ├── __init__.py
│   ├── chief_editor.py      # 主编 Agent：任务拆解与调度
│   ├── data_collector.py    # 数据采集 Agent
│   ├── valuation.py         # 估值建模 Agent
│   └── quality_checker.py   # 风控质检 Agent
├── tools/
│   ├── __init__.py
│   └── api_mock.py          # 模拟财经 API 和知识库
├── main.py                  # 主入口，演示完整流程
├── config.py                # 全局配置（API Key 等）
├── requirements.txt         # 依赖
└── README.md                # 简单说明"# fin_report_agent" 
