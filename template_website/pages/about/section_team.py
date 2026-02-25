"""Team section for the about page."""

import reflex as rx

from ...theme import Colors, FontSizes
from ...components import container, section, header, regular_text
from ...utils import get_translation


TRANSLATIONS = {
    "en": {
        "team_title": "Our Team",
        "team_text": "Our diverse team of professionals brings together expertise from various fields. With backgrounds in design, engineering, strategy, and customer relations, we collaborate to deliver comprehensive solutions. Each team member is passionate about their craft and committed to helping our clients succeed. Together, we create an environment where innovation thrives and great ideas come to life.",
    },
    "nl": {
        "team_title": "Ons Team",
        "team_text": "Ons diverse team van professionals brengt expertise uit verschillende vakgebieden samen. Met achtergronden in design, engineering, strategie en klantrelaties werken wij samen om uitgebreide oplossingen te leveren. Elk teamlid is gepassioneerd over hun vak en toegewijd om onze klanten te helpen slagen. Samen creeren wij een omgeving waar innovatie floreert en geweldige ideeen tot leven komen.",
    },
}


def section_team(language: str) -> rx.Component:
    """
    Create the team section with heading and description.

    Parameters
    ----------
    language : str
        Current language code ("en" or "nl")

    Returns
    -------
    rx.Component
        A section component containing the team information.
    """
    return section(
        container(
            header(
                get_translation(TRANSLATIONS, "team_title", language),
                level=2,
                font_size=FontSizes.section_title,
                text_align="center",
                color=Colors.text["heading"],
            ),
            regular_text(
                get_translation(TRANSLATIONS, "team_text", language),
                color=Colors.text["content"],
                text_align="center",
                max_width="800px",
                margin_x="auto",
            ),
        ),
        background_color=Colors.backgrounds["accent_light"],
        clip_top="gentle_2",
        divider_color=Colors.backgrounds["white"],
    )
