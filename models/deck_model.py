"""
deck_model.py

Master object representing
complete PowerPoint deck.
"""

from typing import List

from pydantic import BaseModel

from models.slide_model import Slide


class Theme(BaseModel):

    name: str

    primary_color: str

    secondary_color: str

    accent_color: str

    font_family: str


class DeckMetadata(BaseModel):

    presentation_title: str

    subtitle: str

    audience: str

    industry: str

    author: str

    date: str

    theme: Theme


class ExecutiveSummary(BaseModel):

    key_message: str

    top_insights: List[str]


class Deck(BaseModel):

    deck_metadata: DeckMetadata

    executive_summary: ExecutiveSummary

    slides: List[Slide]