"""About page composition with all sections."""

import reflex as rx

from .section_hero import section_hero
from .section_content import section_content
from .section_team import section_team
from ..shared_sections import footer, header


def page_about(language: str = "en") -> rx.Component:
    """
    Create the complete about page with all sections.

    Parameters
    ----------
    language : str
        Current language code ("en" or "nl")

    Returns
    -------
    rx.Component
        A fragment containing all sections of the about page in order.
    """
    return rx.fragment(
        header(language, page_key="about"),
        rx.box(
            section_hero(language),
            section_content(language),
            section_team(language),
            id="main-content",
            role="main",
        ),
        footer(language),
    )
