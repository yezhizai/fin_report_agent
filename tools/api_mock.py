import time
import random

def fetch_macro_data(topic: str) -> dict:
    """模拟获取宏观数据"""
    return {
        "GDP_growth": "5.2%",
        "CPI": "0.3%",
        "sector_trend": "moderate expansion"
    }

def query_financial_statements(company: str) -> dict:
    """模拟财报数据"""
    return {
        "company": company,
        "revenue": 12_500_000_000,
        "net_income": 1_800_000_000,
        "debt_to_equity": 0.4,
        "free_cash_flow": 2_100_000_000
    }

def search_risk_factors(industry: str) -> list:
    """模拟风险因子"""
    return [
        "regulatory tightening",
        "supply chain disruption",
        "currency fluctuation"
    ]

def generate_chart_data(values: list, chart_type="line") -> str:
    """模拟生成图表，返回 base64 或 URL"""
    return f"https://chart.googleapis.com/chart?data={','.join(map(str,values))}"