"""Main website state management for global UI components and navigation."""

import reflex as rx

from ..config import config


class WebsiteState(rx.State):
    """Global state for navigation, toast notifications, and language switching."""

    nav_open: bool = False

    toast_visible: bool = False
    toast_message: str = ""
    toast_type: str = "success"

    current_language: str = config.default_language
    language_selector_open: bool = False
    language_selector_mobile_open: bool = False

    def _get_language_from_path(self) -> str:
        path = self.router.url.path
        parts = path.strip("/").split("/")
        if parts and parts[0] in config.supported_languages:
            return parts[0]
        return config.default_language

    @rx.event
    def sync_language(self) -> None:
        """Sync current language from URL path on page load."""
        self.current_language = self._get_language_from_path()

    @rx.event
    def toggle_nav(self) -> None:
        self.nav_open = not self.nav_open
        if self.nav_open:
            self.language_selector_open = False
        else:
            self.language_selector_mobile_open = False

    @rx.event
    def show_toast(self, message: str, toast_type: str = "success") -> None:
        self.toast_message = message
        self.toast_type = toast_type
        self.toast_visible = True

    @rx.event
    def hide_toast(self) -> None:
        self.toast_visible = False

    @rx.event
    def toggle_language_selector(self) -> None:
        self.language_selector_open = not self.language_selector_open
        if self.language_selector_open:
            self.nav_open = False

    @rx.event
    def toggle_language_selector_mobile(self) -> None:
        self.language_selector_mobile_open = not self.language_selector_mobile_open
