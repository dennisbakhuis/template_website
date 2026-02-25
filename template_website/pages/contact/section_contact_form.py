"""Contact form section with form fields for user inquiries."""

import reflex as rx

from ...components import (
    container,
    section,
    form_label,
    form_input,
    form_textarea,
    form_button,
)
from ...theme import Colors, Spacing
from ...states import ContactState
from ...utils import get_translation
from ...config import config


TRANSLATIONS = {
    "en": {
        "name_label": "Name",
        "name_placeholder": "Your name",
        "email_label": "Email",
        "email_placeholder": "your@email.com",
        "message_label": "Message",
        "message_placeholder": "Your message...",
        "turnstile_label": "Verification",
        "submit_button": "Send Message",
    },
    "nl": {
        "name_label": "Naam",
        "name_placeholder": "Uw naam",
        "email_label": "E-mail",
        "email_placeholder": "uw@email.nl",
        "message_label": "Bericht",
        "message_placeholder": "Uw bericht...",
        "turnstile_label": "Verificatie",
        "submit_button": "Verstuur Bericht",
    },
}


def section_contact_form(language: str) -> rx.Component:
    """
    Create the contact form section with name, email, and message fields.

    Parameters
    ----------
    language : str
        Current language code ("en" or "nl")

    Returns
    -------
    rx.Component
        A section component containing the contact form.
    """
    turnstile_scripts = []
    if config.turnstile_enabled:
        turnstile_scripts = [
            rx.script(
                f"""
                window.turnstileToken = null;

                function onTurnstileSuccess(token) {{
                    window.turnstileToken = token;
                    const hiddenInput = document.getElementById('turnstile-token');
                    if (hiddenInput) {{
                        hiddenInput.value = token;
                        const form = document.getElementById('contact-form');
                        if (form) {{
                            form.dispatchEvent(new Event('change', {{ bubbles: true }}));
                        }}
                    }}
                }}

                function onTurnstileError(error) {{
                    window.turnstileToken = null;
                    const hiddenInput = document.getElementById('turnstile-token');
                    if (hiddenInput) {{
                        hiddenInput.value = '';
                        const form = document.getElementById('contact-form');
                        if (form) {{
                            form.dispatchEvent(new Event('change', {{ bubbles: true }}));
                        }}
                    }}
                }}

                (function() {{
                    if (!window.turnstileLoaded) {{
                        var script = document.createElement('script');
                        script.src = 'https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit&onload=onTurnstileLoad&_=' + Date.now();
                        script.async = true;
                        document.head.appendChild(script);
                        window.turnstileLoaded = true;
                    }}
                }})();

                window.onTurnstileLoad = function() {{
                    const container = document.getElementById('turnstile-widget-container');
                    if (container && window.turnstile) {{
                        window.turnstile.render('#turnstile-widget-container', {{
                            sitekey: '{config.turnstile_site_key}',
                            theme: 'light',
                            callback: onTurnstileSuccess,
                            'error-callback': onTurnstileError
                        }});
                        const form = document.getElementById('contact-form');
                        if (form) {{
                            form.dispatchEvent(new Event('change', {{ bubbles: true }}));
                        }}
                    }}
                }};
                """
            ),
        ]

    form_fields = [
        rx.box(
            form_label(
                get_translation(TRANSLATIONS, "name_label", language),
                required=True,
            ),
            form_input(
                name="name",
                placeholder=get_translation(
                    TRANSLATIONS, "name_placeholder", language
                ),
                required=True,
            ),
            margin_bottom="1.5rem",
        ),
        rx.box(
            form_label(
                get_translation(TRANSLATIONS, "email_label", language),
                required=True,
            ),
            form_input(
                name="email",
                placeholder=get_translation(
                    TRANSLATIONS, "email_placeholder", language
                ),
                input_type="email",
                required=True,
                pattern=r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$",
            ),
            margin_bottom="1.5rem",
        ),
        rx.box(
            form_label(
                get_translation(TRANSLATIONS, "message_label", language),
                required=True,
            ),
            form_textarea(
                name="message",
                placeholder=get_translation(
                    TRANSLATIONS, "message_placeholder", language
                ),
                required=True,
            ),
            margin_bottom="1.5rem",
        ),
    ]

    if config.turnstile_enabled:
        form_fields.append(
            rx.box(
                rx.box(
                    form_label(
                        get_translation(TRANSLATIONS, "turnstile_label", language),
                        required=False,
                    ),
                    rx.box(id="turnstile-widget-container"),
                    rx.el.input(
                        type="hidden",
                        id="turnstile-token",
                        name="turnstile_token",
                        value="",
                    ),
                    display="flex",
                    flex_direction="column",
                    gap="0.5rem",
                ),
                rx.box(
                    form_button(
                        label=get_translation(TRANSLATIONS, "submit_button", language),
                        is_loading=ContactState.form_submitting,
                        button_type="submit",
                    ),
                ),
                display="flex",
                justify_content="space-between",
                align_items="flex-end",
                gap="1rem",
                flex_direction=["column", "column", "row", "row"],
            )
        )
    else:
        form_fields.append(
            rx.box(
                form_button(
                    label=get_translation(TRANSLATIONS, "submit_button", language),
                    is_loading=ContactState.form_submitting,
                    button_type="submit",
                ),
                display="flex",
                justify_content=["center", "center", "flex-end", "flex-end"],
                width="100%",
            )
        )

    return section(
        *turnstile_scripts,
        container(
            rx.el.form(
                *form_fields,
                id="contact-form",
                on_submit=ContactState.handle_form_submit,
                reset_on_submit=True,
                background=Colors.backgrounds["accent_light"],
                padding=Spacing.form_padding,
                border_radius="8px",
                box_shadow="0 4px 12px rgba(0, 0, 0, 0.1)",
            ),
        ),
        background_color=Colors.backgrounds["white"],
        padding_top="1rem",
    )
