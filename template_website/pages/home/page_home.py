"""Home page composition with all sections."""

import reflex as rx

from .section_hero import section_hero
from .section_features import section_features
from .section_cta import section_cta
from ..shared_sections import footer, header
from ...components import toast


def page_home(language: str = "en") -> rx.Component:
    """
    Create the complete home page with all sections.

    Parameters
    ----------
    language : str
        Current language code ("en" or "nl")

    Returns
    -------
    rx.Component
        A fragment containing all sections of the home page in order.
    """
    return rx.fragment(
        header(language, page_key="home"),
        rx.box(
            section_hero(language),
            section_features(language),
            section_cta(language),
            id="main-content",
            role="main",
        ),
        footer(language),
        toast(),
    )
