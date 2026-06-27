"""
storyline_model.py

Contains models for Phase-1 Storyline Generation.

GPT generates:
Topic
 ↓
Storyline JSON

This is NOT slide content.
This only defines the presentation flow.
"""

from pydantic import BaseModel, Field
from typing import List, Optional


class StoryFlowItem(BaseModel):

    slide_title: str

    key_message: Optional[str] = None

    supporting_points: List[str] = Field(
        default_factory=list
    )


class Storyline(BaseModel):
    """
    High-level presentation narrative.

    Example:
    Executive Summary
    ↓
    Current State
    ↓
    Analysis
    ↓
    Recommendation
    """

    presentation_title: str

    objective: str

    key_message: str

    story_flow: List[StoryFlowItem] = Field(
        default_factory=list
    )
