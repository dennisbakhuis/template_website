"""Footer component for the entire site."""

import reflex as rx

from ...components import container, section, regular_text
from ...theme import Colors, FontSizes, Layout
from ...utils import get_translation
from ...config import config
from ...translations import ROUTE_MAPPINGS


TRANSLATIONS = {
    "en": {
        "tagline": "Professional services for your needs",
        "quick_links": "Quick Links",
        "home": "Home",
        "about": "About",
        "blog": "Blog",
        "contact": "Contact",
        "contact_info": "Contact Info",
        "copyright": "2025 YourBrand. All rights reserved.",
        "logo_alt": "YourBrand logo",
    },
    "nl": {
        "tagline": "Professionele diensten voor uw behoeften",
        "quick_links": "Snelle Links",
        "home": "Home",
        "about": "Over Ons",
        "blog": "Blog",
        "contact": "Contact",
        "contact_info": "Contactgegevens",
        "copyright": "2025 YourBrand. Alle rechten voorbehouden.",
        "logo_alt": "YourBrand logo",
    },
}


def footer(language: str) -> rx.Component:
    """
    Create the site-wide footer with links and contact information.

    Parameters
    ----------
    language : str
        The current language code (en or nl).

    Returns
    -------
    rx.Component
        A section component containing the complete footer layout.
    """
    quick_links = [
        rx.link(
            get_translation(TRANSLATIONS, "home", language),
            href=ROUTE_MAPPINGS[language]["home"],
            color=Colors.text["link"],
            text_decoration="none",
            font_size=FontSizes.regular,
            _hover={
                "text_decoration": "underline",
                "color": Colors.primary["700"],
            },
        ),
        rx.link(
            get_translation(TRANSLATIONS, "about", language),
            href=ROUTE_MAPPINGS[language]["about"],
            color=Colors.text["link"],
            text_decoration="none",
            font_size=FontSizes.regular,
            _hover={
                "text_decoration": "underline",
                "color": Colors.primary["700"],
            },
        ),
    ]

    if config.blog_enabled:
        quick_links.append(
            rx.link(
                get_translation(TRANSLATIONS, "blog", language),
                href=ROUTE_MAPPINGS[language]["blog"],
                color=Colors.text["link"],
                text_decoration="none",
                font_size=FontSizes.regular,
                _hover={
                    "text_decoration": "underline",
                    "color": Colors.primary["700"],
                },
            )
        )

    quick_links.append(
        rx.link(
            get_translation(TRANSLATIONS, "contact", language),
            href=ROUTE_MAPPINGS[language]["contact"],
            color=Colors.text["link"],
            text_decoration="none",
            font_size=FontSizes.regular,
            _hover={
                "text_decoration": "underline",
                "color": Colors.primary["700"],
            },
        )
    )

    return section(
        container(
            rx.box(
                rx.box(
                    rx.image(
                        src="/images/shared/logo.svg",
                        alt=get_translation(TRANSLATIONS, "logo_alt", language),
                        width="100%",
                        max_width="250px",
                        loading="lazy",
                    ),
                    regular_text(
                        get_translation(TRANSLATIONS, "tagline", language),
                        color=Colors.text["secondary"],
                        margin_top="1rem",
                    ),
                    flex=["none", "none", "none", "1"],
                    text_align=["center", "center", "center", "left"],
                    margin_bottom=["2rem", "2rem", "2rem", "0"],
                ),
                rx.box(
                    rx.text(
                        get_translation(TRANSLATIONS, "quick_links", language),
                        font_size=FontSizes.regular,
                        font_weight="700",
                        color=Colors.text["heading"],
                        margin_bottom="0.75rem",
                    ),
                    rx.vstack(
                        *quick_links,
                        spacing="2",
                        align_items=["center", "center", "center", "flex-start"],
                    ),
                    flex=["none", "none", "none", "1"],
                    text_align=["center", "center", "center", "left"],
                    margin_bottom=["2rem", "2rem", "2rem", "0"],
                ),
                rx.box(
                    rx.text(
                        get_translation(TRANSLATIONS, "contact_info", language),
                        font_size=FontSizes.regular,
                        font_weight="700",
                        color=Colors.text["heading"],
                        margin_bottom="0.75rem",
                    ),
                    rx.vstack(
                        rx.link(
                            "info@example.com",
                            href="mailto:info@example.com",
                            color=Colors.text["secondary"],
                            font_size=FontSizes.regular,
                            text_decoration="none",
                            _hover={
                                "text_decoration": "underline",
                                "color": Colors.primary["700"],
                            },
                        ),
                        rx.link(
                            "+1 234 567 890",
                            href="tel:+1234567890",
                            color=Colors.text["secondary"],
                            font_size=FontSizes.regular,
                            text_decoration="none",
                            _hover={
                                "text_decoration": "underline",
                                "color": Colors.primary["700"],
                            },
                        ),
                        spacing="2",
                        align_items=["center", "center", "center", "flex-start"],
                    ),
                    flex=["none", "none", "none", "1"],
                    text_align=["center", "center", "center", "left"],
                ),
                display=Layout.responsive_flex,
                gap=["0", "0", "2rem", "2rem"],
                align_items=["center", "center", "flex-start", "flex-start"],
                role="contentinfo",
            ),
            rx.box(
                rx.text(
                    f"© {get_translation(TRANSLATIONS, 'copyright', language)}",
                    color=Colors.text["muted"],
                    font_size=FontSizes.regular,
                    text_align="center",
                ),
                margin_top="2rem",
                padding_top="1.5rem",
                border_top=f"1px solid {Colors.borders['light']}",
                width="100%",
            ),
        ),
        id="footer",
        padding_bottom="0.5rem",
        background_color=Colors.backgrounds["accent_light"],
        clip_top="gentle_2",
        divider_color=Colors.backgrounds["white"],
    )
