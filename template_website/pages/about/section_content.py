"""Content section for the about page with company information."""

import reflex as rx

from ...theme import Colors
from ...components import container, section, regular_text
from ...utils import get_translation


TRANSLATIONS = {
    "en": {
        "paragraph_1": "At YourBrand, we believe in the power of innovation and dedication. Founded with a vision to deliver exceptional services, we have grown into a trusted partner for businesses and individuals alike. Our commitment to quality and customer satisfaction drives everything we do, from initial consultation to final delivery.",
        "paragraph_2": "Over the years, we have built a reputation for excellence by combining industry expertise with a personal approach. We understand that every client is unique, which is why we tailor our solutions to meet your specific needs. Our team works collaboratively to ensure that your goals become our goals, delivering results that make a real difference.",
    },
    "nl": {
        "paragraph_1": "Bij YourBrand geloven we in de kracht van innovatie en toewijding. Opgericht met een visie om uitzonderlijke diensten te leveren, zijn we uitgegroeid tot een vertrouwde partner voor bedrijven en particulieren. Onze toewijding aan kwaliteit en klanttevredenheid drijft alles wat we doen, van eerste consultatie tot uiteindelijke oplevering.",
        "paragraph_2": "Door de jaren heen hebben we een reputatie opgebouwd voor excellentie door branche-expertise te combineren met een persoonlijke aanpak. We begrijpen dat elke klant uniek is, daarom stemmen we onze oplossingen af op uw specifieke behoeften. Ons team werkt samen om ervoor te zorgen dat uw doelen onze doelen worden en levert resultaten die echt een verschil maken.",
    },
}


def section_content(language: str) -> rx.Component:
    """
    Create the about page content section with company description.

    Parameters
    ----------
    language : str
        Current language code ("en" or "nl")

    Returns
    -------
    rx.Component
        A section component containing paragraphs about the company.
    """
    return section(
        container(
            regular_text(
                get_translation(TRANSLATIONS, "paragraph_1", language),
                color=Colors.text["content"],
                margin_bottom="1.5rem",
            ),
            regular_text(
                get_translation(TRANSLATIONS, "paragraph_2", language),
                color=Colors.text["content"],
            ),
        ),
        background_color=Colors.backgrounds["white"],
    )
