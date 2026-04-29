from tools.api_mock import fetch_macro_data, query_financial_statements, search_risk_factors

class DataCollectorAgent:
    def get_macro_data(self, topic: str) -> dict:
        """数据采集：宏观数据"""
        print(f"    [Collector] 采集宏观数据: {topic}")
        return fetch_macro_data(topic)

    def get_financials(self, company: str) -> dict:
        """数据采集：财报"""
        print(f"    [Collector] 查询财报: {company}")
        return query_financial_statements(company)

    def scan_risks(self, industry: str) -> list:
        """风险扫描"""
        print(f"    [Collector] 扫描风险因子: {industry}")
        return search_risk_factors(industry)

    def retry(self, task_name: str) -> dict:
        """修正重试（模拟）"""
        print(f"    [Collector] 重试任务: {task_name}")
        return {"retry": "success", "data": f"corrected_{task_name}"}