"""Blog list section displaying grid of blog post cards."""

import reflex as rx

from ...theme import Colors, FontSizes
from ...components import container, blog_card, section
from ...utils import get_translation


TRANSLATIONS = {
    "en": {
        "no_posts": "No blog posts available yet.",
    },
    "nl": {
        "no_posts": "Nog geen blogposts beschikbaar.",
    },
}


def section_blog_list(language: str, posts: list[dict] = []) -> rx.Component:
    """
    Display a grid of blog post cards.

    Parameters
    ----------
    language : str
        Current language code ("en" or "nl")
    posts : list[dict]
        List of blog post dictionaries to display

    Returns
    -------
    rx.Component
        A section component containing blog cards or an empty state message.
    """
    return section(
        container(
            rx.cond(
                len(posts) > 0,
                rx.vstack(
                    rx.foreach(
                        posts,
                        lambda post, index: blog_card(
                            post, language=language, flip=index % 2 == 1
                        ),
                    ),
                    spacing="5",
                    width="100%",
                ),
                rx.vstack(
                    rx.text(
                        get_translation(TRANSLATIONS, "no_posts", language),
                        color=Colors.text["muted"],
                        font_size=FontSizes.regular,
                    ),
                    align_items="center",
                ),
            ),
        ),
        background=Colors.backgrounds["white"],
    )
