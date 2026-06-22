"""
研究报告模板配置模块

定义 AI Agent 生成研究报告的结构模板，包括报告类型、章节结构、
分析维度和输出格式。模板可被 Agent 调用生成结构化的研究报告。

用法:
    from report_templates import get_template, list_templates

    template = get_template("market_analysis")
    report = template.render(data)
"""

from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class ReportSection:
    """报告章节定义"""
    title: str
    description: str
    required: bool = True
    max_length_chars: Optional[int] = None


@dataclass
class ReportTemplate:
    """研究报告模板"""
    id: str
    name: str
    description: str
    version: str
    sections: List[ReportSection]
    analysis_dimensions: List[str]
    output_formats: List[str] = field(default_factory=lambda: ["markdown", "json"])


# ============================================================
# 内置模板
# ============================================================

MARKET_ANALYSIS = ReportTemplate(
    id="market_analysis",
    name="市场分析报告",
    description="多维度市场行情分析，涵盖趋势、波动率、资金流向和技术指标",
    version="1.0",
    sections=[
        ReportSection("市场概览", "主要指数/资产的当前状态和近期表现"),
        ReportSection("趋势分析", "短期和中期趋势判断，含关键支撑/阻力位"),
        ReportSection("波动率分析", "波动率变化、历史分位和异常波动检测"),
        ReportSection("资金流向", "成交量变化、大单流向和持仓变化"),
        ReportSection("技术指标", "RSI、MACD、布林带等技术指标综合判断"),
        ReportSection("结论与建议", "综合以上分析的结论和操作建议", required=True, max_length_chars=500),
    ],
    analysis_dimensions=["趋势", "波动率", "资金流", "技术面"],
)

ASSET_RESEARCH = ReportTemplate(
    id="asset_research",
    name="资产研究报告",
    description="对特定资产的深度研究，包括基本面、技术面和市场情绪",
    version="1.0",
    sections=[
        ReportSection("资产概况", "资产基本信息、流通市值、交易对"),
        ReportSection("基本面分析", "项目/资产的核心指标和近期动态"),
        ReportSection("技术面分析", "价格走势、关键指标和形态识别"),
        ReportSection("市场情绪", "社交媒体热度、资金流入流出、持仓变化"),
        ReportSection("风险评估", "潜在风险因子、波动风险、流动性风险"),
        ReportSection("研究结论", "综合评级和建议", required=True, max_length_chars=800),
    ],
    analysis_dimensions=["基本面", "技术面", "情绪面", "风险"],
)

STRATEGY_REVIEW = ReportTemplate(
    id="strategy_review",
    name="策略回顾报告",
    description="对交易策略的历史表现进行回顾和分析",
    version="1.0",
    sections=[
        ReportSection("策略概览", "策略基本信息、运行周期和总体表现"),
        ReportSection("收益分析", "收益率曲线、最大回撤、夏普比率"),
        ReportSection("交易分析", "胜率、盈亏比、持仓时间分布"),
        ReportSection("风险分析", "VaR、下行风险、回撤分析"),
        ReportSection("改进建议", "基于历史数据的策略优化建议", required=True, max_length_chars=1000),
    ],
    analysis_dimensions=["收益", "风险", "交易质量"],
)

# ============================================================
# 模板注册表
# ============================================================

_TEMPLATES = {
    t.id: t
    for t in [MARKET_ANALYSIS, ASSET_RESEARCH, STRATEGY_REVIEW]
}


def get_template(template_id: str) -> ReportTemplate:
    """获取指定 ID 的报告模板"""
    if template_id not in _TEMPLATES:
        raise KeyError(f"未知模板: {template_id}，可用模板: {list(_TEMPLATES.keys())}")
    return _TEMPLATES[template_id]


def list_templates() -> List[dict]:
    """列出所有可用报告模板"""
    return [
        {
            "id": t.id,
            "name": t.name,
            "description": t.description,
            "version": t.version,
            "sections_count": len(t.sections),
            "analysis_dimensions": t.analysis_dimensions,
        }
        for t in _TEMPLATES.values()
    ]
