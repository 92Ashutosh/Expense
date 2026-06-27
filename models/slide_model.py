"""
slide_model.py

Defines every slide structure
returned by GPT.
"""

from typing import List, Optional

from pydantic import BaseModel


class InsightCard(BaseModel):

    title: str

    value: Optional[str] = None

    description: str

    icon: Optional[str] = None

    image_search_query: Optional[str] = None


class KPI(BaseModel):

    label: str

    value: str

    trend: Optional[str] = None

    change: Optional[str] = None


class Recommendation(BaseModel):

    priority: str = "Medium"

    title: str

    description: Optional[str] = None

    business_impact: Optional[str] = None


class TimelineMilestone(BaseModel):

    date: str

    title: str

    description: str


class ChartSeries(BaseModel):

    name: str

    values: List[float]


class ChartData(BaseModel):

    categories: List[str]

    series: List[ChartSeries]


class TableData(BaseModel):

    headers: List[str]

    rows: List[List[str]]


class SlideContent(BaseModel):
    """
    Generic content container.

    Different slide types
    will use different fields.
    """

    title: Optional[str] = None

    subtitle: Optional[str] = None

    description: Optional[str] = None

    bullets: Optional[List[str]] = None

    image_search_query: Optional[str] = None

    insight_cards: Optional[List[InsightCard]] = None

    kpis: Optional[List[KPI]] = None

    recommendations: Optional[List[Recommendation]] = None

    milestones: Optional[List[TimelineMilestone]] = None

    chart_data: Optional[ChartData] = None

    table_data: Optional[TableData] = None


class Slide(BaseModel):

    slide_type: str

    content: SlideContent

