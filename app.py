"""
app.py

Main Streamlit entry point.
"""

import re

import streamlit as st

from services.storyline_generator import (
    StorylineGenerator
)

from services.slide_generator import (
    SlideGenerator
)

from services.validation_service import (
    ValidationService
)

from ppt.renderer import (
    PresentationRenderer
)

from config.settings import (
    Settings
)


st.set_page_config(

    page_title=Settings.PAGE_TITLE,

    page_icon=Settings.PAGE_ICON,

    layout="wide"
)


def safe_ppt_filename(
    topic: str
) -> str:

    filename = re.sub(
        r'[<>:"/\\|?*]+',
        "_",
        topic.strip()
    )

    filename = re.sub(
        r"\s+",
        " ",
        filename
    ).strip(" .")

    return filename or "presentation"


def generate_presentation(
    topic: str
):

    # --------------------------------
    # Phase 1
    # Storyline Generation
    # --------------------------------

    storyline = (
        StorylineGenerator()
        .generate(topic)
    )

    # --------------------------------
    # Phase 2
    # Deck JSON Generation
    # --------------------------------

    deck = (
        SlideGenerator()
        .generate(storyline)
    )

    # --------------------------------
    # Phase 3
    # Validation
    # --------------------------------

    ValidationService.validate_deck(
        deck
    )

    # --------------------------------
    # Phase 4
    # Render PPT
    # --------------------------------

    renderer = (
        PresentationRenderer()
    )

    renderer.render(deck)

    output_path = (

        Settings
        .GENERATED_PPT_DIR /

        f"{safe_ppt_filename(topic)}.pptx"
    )

    renderer.save(output_path)

    return output_path


def main():

    st.title(
        "AI Executive PPT Generator"
    )

    topic = st.text_input(
        "Enter Topic"
    )

    if st.button(
        "Generate PPT"
    ):

        if not topic:

            st.warning(
                "Enter topic first."
            )

            return

        with st.spinner(
            "Generating..."
        ):

            try:

                ppt_path = (
                    generate_presentation(
                        topic
                    )
                )

            except Exception as exc:

                st.error(
                    f"Generation failed: {exc}"
                )

                return

        st.success(
            "Presentation Generated"
        )

        with open(
            ppt_path,
            "rb"
        ) as file:

            st.download_button(

                label="Download PPT",

                data=file,

                file_name=(
                    ppt_path.name
                ),

                mime=(
                    "application/"
                    "vnd.openxmlformats-"
                    "officedocument."
                    "presentationml."
                    "presentation"
                )
            )


if __name__ == "__main__":

    main()
