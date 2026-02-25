"""Contact form state management."""

import reflex as rx
import asyncio
from typing import AsyncGenerator

from ..models import EmailAddress
from ..services.email_service import send_contact_form_email
from ..services.turnstile_service import verify_turnstile_token
from ..config import config


class ContactState(rx.State):
    """State manager for contact form functionality."""

    form_submitting: bool = False

    @rx.event
    async def handle_form_submit(self, form_data: dict) -> AsyncGenerator[None, None]:
        if self.form_submitting:
            return

        self.form_submitting = True
        yield

        name = (form_data.get("name") or "").strip()
        email = (form_data.get("email") or "").strip()
        message = (form_data.get("message") or "").strip()
        turnstile_token = (form_data.get("turnstile_token") or "").strip()

        from .website_state import WebsiteState

        website_state = await self.get_state(WebsiteState)

        if config.turnstile_enabled:
            is_valid = await verify_turnstile_token(turnstile_token)
            if not is_valid:
                self.form_submitting = False
                website_state.show_toast(  # type: ignore[operator]
                    "Bot verification failed. Please refresh the page.",
                    "error",
                )
                yield

                await asyncio.sleep(5)
                website_state.hide_toast()  # type: ignore[operator]
                return

        email_sent = send_contact_form_email(
            name=name,
            email=email,
            message=message,
        )

        self.form_submitting = False

        if email_sent:
            website_state.show_toast(  # type: ignore[operator]
                "Thank you for your message! We will get back to you soon.",
                "success",
            )
            yield

            await asyncio.sleep(5)
            website_state.hide_toast()  # type: ignore[operator]
        else:
            website_state.show_toast(  # type: ignore[operator]
                "Failed to send message. Please try again later.",
                "error",
            )
            yield

            await asyncio.sleep(5)
            website_state.hide_toast()  # type: ignore[operator]
