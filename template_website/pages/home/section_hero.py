"""Hero section for the home page with title, subtitle, and CTA."""

import reflex as rx

from ...theme import Colors, FontSizes, Layout, ImageDimensions
from ...components import container, section, hero_banner, header, jumbo_text, button
from ...utils import get_translation
from ...translations import ROUTE_MAPPINGS


TRANSLATIONS = {
    "en": {
        "hero_title": "Welcome to YourBrand",
        "hero_subtitle": "Professional services tailored to your needs",
        "hero_cta": "Get in Touch",
        "hero_image_alt": "YourBrand hero banner",
    },
    "nl": {
        "hero_title": "Welkom bij YourBrand",
        "hero_subtitle": "Professionele diensten op maat voor uw behoeften",
        "hero_cta": "Neem Contact Op",
        "hero_image_alt": "YourBrand hero banner",
    },
}


def section_hero(language: str) -> rx.Component:
    """
    Create the home page hero section with tagline and call-to-action.

    Parameters
    ----------
    language : str
        Current language code ("en" or "nl")

    Returns
    -------
    rx.Component
        A section component containing the hero banner with overlaid content.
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
                rx.box(
                    button(
                        get_translation(TRANSLATIONS, "hero_cta", language),
                        href=ROUTE_MAPPINGS[language]["contact"],
                    ),
                    margin_top="2rem",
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
            image_src_fallback="/images/page_home/hero.svg",
            alt_text=get_translation(TRANSLATIONS, "hero_image_alt", language),
            dimensions=ImageDimensions.hero_banner_home,
            gradient="linear-gradient(180deg, rgba(255,255,255,.55) 0%, rgba(59,130,246,.35) 100%)",
            content=hero_content,
        ),
        padding_top="0",
        padding_bottom="3rem",
        position="relative",
        min_height=Layout.hero_min_height,
        clip_bottom="gentle_1",
        divider_color=Colors.backgrounds["white"],
    )
