"""Features section displaying service highlights in a card grid."""

import reflex as rx

from ...theme import Colors
from ...components import container, section, information_cards_grid, CardConfig
from ...utils import get_translation
from ...translations import ROUTE_MAPPINGS


TRANSLATIONS = {
    "en": {
        "feature_1_title": "Quality Service",
        "feature_1_desc": "We are committed to delivering exceptional quality in everything we do. Our rigorous standards ensure that every project meets and exceeds your expectations.",
        "feature_2_title": "Expert Team",
        "feature_2_desc": "Our team of seasoned professionals brings years of industry experience. We combine deep expertise with innovative thinking to solve your most complex challenges.",
        "feature_3_title": "Fast Delivery",
        "feature_3_desc": "Time matters. We streamline our processes to deliver results quickly without compromising on quality. Your deadlines are our priority.",
        "learn_more": "Learn more",
    },
    "nl": {
        "feature_1_title": "Kwaliteitsservice",
        "feature_1_desc": "Wij zijn toegewijd aan het leveren van uitzonderlijke kwaliteit in alles wat we doen. Onze strenge normen zorgen ervoor dat elk project aan uw verwachtingen voldoet.",
        "feature_2_title": "Expertteam",
        "feature_2_desc": "Ons team van ervaren professionals brengt jarenlange branche-ervaring mee. Wij combineren diepgaande expertise met innovatief denken om uw uitdagingen op te lossen.",
        "feature_3_title": "Snelle Levering",
        "feature_3_desc": "Tijd is belangrijk. Wij stroomlijnen onze processen om snel resultaten te leveren zonder concessies aan kwaliteit. Uw deadlines zijn onze prioriteit.",
        "learn_more": "Meer info",
    },
}


def section_features(language: str) -> rx.Component:
    """
    Create the features section with three information cards.

    Parameters
    ----------
    language : str
        Current language code ("en" or "nl")

    Returns
    -------
    rx.Component
        A section component containing a responsive grid of feature cards.
    """
    cards = [
        CardConfig(
            title=get_translation(TRANSLATIONS, "feature_1_title", language),
            description=get_translation(TRANSLATIONS, "feature_1_desc", language),
            icon="",
            show_box=True,
            button_text=get_translation(TRANSLATIONS, "learn_more", language),
            button_link=ROUTE_MAPPINGS[language]["about"],
        ),
        CardConfig(
            title=get_translation(TRANSLATIONS, "feature_2_title", language),
            description=get_translation(TRANSLATIONS, "feature_2_desc", language),
            icon="",
            show_box=True,
            button_text=get_translation(TRANSLATIONS, "learn_more", language),
            button_link=ROUTE_MAPPINGS[language]["about"],
        ),
        CardConfig(
            title=get_translation(TRANSLATIONS, "feature_3_title", language),
            description=get_translation(TRANSLATIONS, "feature_3_desc", language),
            icon="",
            show_box=True,
            button_text=get_translation(TRANSLATIONS, "learn_more", language),
            button_link=ROUTE_MAPPINGS[language]["contact"],
        ),
    ]

    return section(
        container(
            information_cards_grid(
                cards=cards,
                columns=[1, 1, 3],
            ),
        ),
        background_color=Colors.backgrounds["accent_light"],
    )
