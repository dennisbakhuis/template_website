"""Blog page composition with all sections."""

import reflex as rx

from .section_hero import section_hero
from .section_blog_list import section_blog_list
from ..shared_sections import footer, header
from ...components import breadcrumb_schema
from ...translations import BREADCRUMB_NAMES
from ...config import config


def page_blog(language: str = "en", posts: list = []) -> rx.Component:
    """
    Create the complete blog page with all sections.

    Parameters
    ----------
    language : str
        Current language code ("en" or "nl")
    posts : list
        List of blog post dictionaries to display for the given language

    Returns
    -------
    rx.Component
        A fragment containing all sections of the blog page in order.
    """
    breadcrumb_items = [
        {
            "name": BREADCRUMB_NAMES.get(language, {}).get("home", "Home"),
            "url": f"{config.site_url}/{language}",
        },
        {
            "name": BREADCRUMB_NAMES.get(language, {}).get("blog", "Blog"),
            "url": f"{config.site_url}/{language}/blog/",
        },
    ]

    return rx.fragment(
        breadcrumb_schema(breadcrumb_items),
        header(language, page_key="blog"),
        rx.box(
            section_hero(language),
            section_blog_list(language, posts),
            id="main-content",
            role="main",
        ),
        footer(language),
    )
