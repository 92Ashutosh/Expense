"""
chart_renderer.py
"""

from pptx.chart.data import (
    CategoryChartData
)

from pptx.enum.chart import (
    XL_CHART_TYPE
)

from pptx.util import Inches


class ChartRenderer:

    @staticmethod
    def render_bar_chart(
        slide,
        chart_json
    ):

        chart_data = (
            CategoryChartData()
        )

        chart_data.categories = (
            chart_json["categories"]
        )

        for series in chart_json["series"]:

            chart_data.add_series(

                series["name"],

                series["values"]
            )

        slide.shapes.add_chart(

            XL_CHART_TYPE.COLUMN_CLUSTERED,

            Inches(1),

            Inches(1.5),

            Inches(7),

            Inches(4),

            chart_data
        )

    @staticmethod
    def render_line_chart(
        slide,
        chart_json
    ):

        chart_data = (
            CategoryChartData()
        )

        chart_data.categories = (
            chart_json["categories"]
        )

        for series in chart_json["series"]:

            chart_data.add_series(

                series["name"],

                series["values"]
            )

        slide.shapes.add_chart(

            XL_CHART_TYPE.LINE,

            Inches(1),

            Inches(1.5),

            Inches(7),

            Inches(4),

            chart_data
        )