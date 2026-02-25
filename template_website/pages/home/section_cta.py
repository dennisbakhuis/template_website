"""Call-to-action section encouraging users to get started."""

import reflex as rx

from ...theme import Colors, FontSizes
from ...components import container, section, header, regular_text, button
from ...utils import get_translation
from ...translations import ROUTE_MAPPINGS


TRANSLATIONS = {
    "en": {
        "cta_title": "Ready to Get Started?",
        "cta_text": "Whether you have a question, need a consultation, or want to discuss your next project, we are here to help. Reach out to our team and let us show you what we can do.",
        "cta_button": "Contact Us",
    },
    "nl": {
        "cta_title": "Klaar om te Beginnen?",
        "cta_text": "Of u nu een vraag heeft, een consultatie nodig heeft of uw volgende project wilt bespreken, wij staan voor u klaar. Neem contact op met ons team en laat ons u laten zien wat wij kunnen doen.",
        "cta_button": "Neem Contact Op",
    },
}


def section_cta(language: str) -> rx.Component:
    """
    Create the call-to-action section with heading, text, and button.

    Parameters
    ----------
    language : str
        Current language code ("en" or "nl")

    Returns
    -------
    rx.Component
        A section component containing the CTA content.
    """
    return section(
        container(
            rx.box(
                header(
                    get_translation(TRANSLATIONS, "cta_title", language),
                    level=2,
                    font_size=FontSizes.section_title,
                    text_align="center",
                    color=Colors.text["heading"],
                ),
                regular_text(
                    get_translation(TRANSLATIONS, "cta_text", language),
                    color=Colors.text["content"],
                    text_align="center",
                    max_width="700px",
                    margin_x="auto",
                ),
                rx.box(
                    button(
                        get_translation(TRANSLATIONS, "cta_button", language),
                        href=ROUTE_MAPPINGS[language]["contact"],
                    ),
                    display="flex",
                    justify_content="center",
                    margin_top="2rem",
                ),
                display="flex",
                flex_direction="column",
                align_items="center",
            ),
        ),
        background_color=Colors.backgrounds["white"],
        clip_top="gentle_1",
        divider_color=Colors.backgrounds["accent_light"],
    )
