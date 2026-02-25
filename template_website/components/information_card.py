"""Information card component for displaying service or feature information."""

from typing import Any

import reflex as rx

from ..theme import Colors, FontSizes, Layout
from .button import button
from .header import header


def information_card(
    title: str | rx.Var,
    description: str | rx.Var,
    icon: str = "",
    bg_color: str = "white",
    show_box: bool = True,
    button_text: str | rx.Var = "Learn more",
    button_link: str | rx.Var = "#",
) -> rx.Component:
    """
    Create an information card with title, description, and button.

    Parameters
    ----------
    title : str
        Card title text.
    description : str
        Card description text.
    icon : str, optional
        Icon text or emoji to display above the title.
    bg_color : str, optional
        Background color for the card.
    show_box : bool, optional
        Whether to show the card box border and shadow.
    button_text : str, optional
        Text for the call-to-action button.
    button_link : str, optional
        URL for the call-to-action button.

    Returns
    -------
    rx.Component
        A styled information card component.
    """
    box_styles: dict[str, Any] = {"bg": "transparent", "padding": "2rem"}
    if show_box:
        box_styles.update(
            {
                "bg": bg_color,
                "border_radius": "12px",
                "padding": "2rem",
                "box_shadow": "0 4px 6px rgba(0, 0, 0, 0.05)",
                "border": f"1px solid {Colors.borders['light']}",
                "transition": "all 0.3s ease",
                "_hover": {
                    "transform": "translateY(-4px)",
                    "box_shadow": "0 8px 25px rgba(0, 0, 0, 0.1)",
                },
            }
        )

    icon_element = rx.fragment()
    if icon:
        icon_element = rx.box(
            rx.text(icon, font_size="3rem"),
            display="flex",
            justify_content="center",
            align_items="center",
            margin_bottom="1rem",
        )

    return rx.box(
        rx.vstack(
            rx.vstack(
                icon_element,
                header(
                    title,
                    level=2,
                    font_size=FontSizes.card_title,
                    font_weight="600",
                    color=Colors.text["heading"],
                    text_align="center",
                ),
                rx.text(
                    description,
                    text_align="center",
                    color=Colors.text["heading"],
                    line_height="1.6",
                    font_size=FontSizes.regular,
                ),
                spacing="3",
                align="center",
                flex="1",
            ),
            rx.box(
                button(button_text, href=button_link),
                display="flex",
                justify_content="center",
                width="100%",
                margin_top="1rem",
            ),
            spacing="0",
            align="center",
            height="100%",
        ),
        height="100%",
        width="100%",
        max_width=Layout.card_max_width,
        min_width=Layout.card_min_width,
        display="flex",
        **box_styles,
    )
