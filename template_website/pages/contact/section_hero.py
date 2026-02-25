"""Hero section for the contact page."""

import reflex as rx

from ...theme import Colors, FontSizes, ImageDimensions
from ...components import container, section, hero_banner, jumbo_text, header
from ...utils import get_translation


TRANSLATIONS = {
    "en": {
        "hero_title": "Contact Us",
        "hero_subtitle": "We would love to hear from you",
        "hero_image_alt": "Contact YourBrand hero banner",
    },
    "nl": {
        "hero_title": "Neem Contact Op",
        "hero_subtitle": "Wij horen graag van u",
        "hero_image_alt": "Contact YourBrand hero banner",
    },
}


def section_hero(language: str) -> rx.Component:
    """
    Create the contact page hero section.

    Parameters
    ----------
    language : str
        Current language code ("en" or "nl")

    Returns
    -------
    rx.Component
        A section component containing the hero banner with title.
    """
    hero_content = container(
        rx.box(
            rx.vstack(
                jumbo_text(
                    get_translation(TRANSLATIONS, "hero_title", language),
                    text_align="center",
                ),
                header(
                    get_translation(TRANSLATIONS, "hero_subtitle", language),
                    level=1,
                    color=Colors.text["heading"],
                    text_align="center",
                    opacity="0.95",
                    font_weight="600",
                    line_height="1.15",
                    font_size=FontSizes.hero_subtitle,
                ),
                spacing="2",
                align="center",
            ),
            display="flex",
            align_items="center",
            justify_content="center",
            height="100%",
            padding_top="40px",
        ),
        position="relative",
        z_index="2",
        display="flex",
        align_items="center",
        justify_content="center",
        height="100%",
    )

    return section(
        hero_banner(
            image_src_fallback="/images/page_contact/hero.svg",
            alt_text=get_translation(TRANSLATIONS, "hero_image_alt", language),
            dimensions=ImageDimensions.hero_banner,
            gradient="linear-gradient(180deg, rgba(255,255,255,.55) 0%, rgba(59,130,246,.35) 100%)",
            content=hero_content,
        ),
        padding_top="0",
        position="relative",
        height="500px",
        clip_bottom="gentle_1",
        divider_color=Colors.backgrounds["white"],
    )
