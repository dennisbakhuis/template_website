"""Hero section for the about page."""

import reflex as rx

from ...theme import Colors, FontSizes, ImageDimensions
from ...components import container, section, hero_banner, header, jumbo_text
from ...utils import get_translation


TRANSLATIONS = {
    "en": {
        "hero_title": "About Us",
        "hero_subtitle": "Learn more about our story, mission, and team",
        "hero_image_alt": "About YourBrand hero banner",
    },
    "nl": {
        "hero_title": "Over Ons",
        "hero_subtitle": "Leer meer over ons verhaal, onze missie en ons team",
        "hero_image_alt": "Over YourBrand hero banner",
    },
}


def section_hero(language: str) -> rx.Component:
    """
    Create the about page hero section.

    Parameters
    ----------
    language : str
        Current language code ("en" or "nl")

    Returns
    -------
    rx.Component
        A section component containing the hero banner with title and subtitle.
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
            image_src_fallback="/images/page_about/hero.svg",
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
