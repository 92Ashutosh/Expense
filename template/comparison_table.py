"""
comparison_table.py

Consulting style
comparison tables.
"""

from pptx.util import Inches


class ComparisonTableSlide:

    @staticmethod
    def render(
        prs,
        slide_data
    ):

        slide = prs.slides.add_slide(
            prs.slide_layouts[5]
        )

        rows = len(
            slide_data.content.rows
        ) + 1

        cols = len(
            slide_data.content.headers
        )

        table = slide.shapes.add_table(
            rows,
            cols,
            Inches(0.5),
            Inches(1.5),
            Inches(8.5),
            Inches(2.5)
        ).table

        headers = (
            slide_data.content.headers
        )

        for col, header in enumerate(
            headers
        ):
            table.cell(
                0,
                col
            ).text = header

        for row_idx, row_data in enumerate(
            slide_data.content.rows,
            start=1
        ):

            for col_idx, value in enumerate(
                row_data
            ):

                table.cell(
                    row_idx,
                    col_idx
                ).text = str(value)

        return slide