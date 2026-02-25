"""Hero section for the 404 not found page."""

import reflex as rx

from ...theme import Colors, ImageDimensions
from ...components import section, hero_banner


def section_hero() -> rx.Component:
    """
    Create the 404 page hero section with background image.

    Returns
    -------
    rx.Component
        A section component containing a hero banner with background image.
    """
    return section(
        hero_banner(
            image_src_fallback="/images/page_not_found/hero.svg",
            alt_text="Page not found",
            dimensions=ImageDimensions.hero_banner,
            gradient="linear-gradient(180deg, rgba(255,255,255,.55) 0%, rgba(59,130,246,.35) 100%)",
            content=None,
        ),
        padding_top="0",
        position="relative",
        height="400px",
        clip_bottom="gentle_2",
        divider_color=Colors.backgrounds["white"],
    )
