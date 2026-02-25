"""Contact form model."""

from pydantic import BaseModel, Field, ConfigDict
from .email_address import EmailAddress
from ..config import config


class ContactForm(BaseModel):
    """Simplified contact form: name, email, message."""

    model_config = ConfigDict(
        frozen=False,
        validate_assignment=True,
        arbitrary_types_allowed=True,
    )

    name: str = ""
    email: EmailAddress = Field(default_factory=EmailAddress)
    message: str = ""
    turnstile_token: str = ""

    def is_valid(self) -> bool:
        if not self.name:
            return False
        if not self.email.is_valid():
            return False
        if not self.message:
            return False
        if config.turnstile_enabled and not self.turnstile_token:
            return False
        return True

    def reset(self) -> "ContactForm":
        return ContactForm()
