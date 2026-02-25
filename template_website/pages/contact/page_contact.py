"""Contact page composition with all sections."""

import reflex as rx

from .section_hero import section_hero
from .section_contact_form import section_contact_form
from ..shared_sections import footer, header
from ...components import toast, breadcrumb_schema
from ...translations import BREADCRUMB_NAMES
from ...config import config


def page_contact(language: str = "en") -> rx.Component:
    """
    Create the complete contact page with all sections.

    Parameters
    ----------
    language : str
        Current language code ("en" or "nl")

    Returns
    -------
    rx.Component
        A fragment containing all sections of the contact page in order.
    """
    breadcrumb_items = [
        {
            "name": BREADCRUMB_NAMES.get(language, {}).get("home", "Home"),
            "url": f"{config.site_url}/{language}",
        },
        {
            "name": BREADCRUMB_NAMES.get(language, {}).get("contact", "Contact"),
            "url": f"{config.site_url}/{language}/contact",
        },
    ]

    return rx.fragment(
        breadcrumb_schema(breadcrumb_items),
        header(language, page_key="contact"),
        rx.box(
            section_hero(language),
            section_contact_form(language),
            id="main-content",
            role="main",
        ),
        footer(language),
        toast(),
    )
