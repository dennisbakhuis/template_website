"""Email address validation model."""

from pydantic import field_validator
from .validated_field import ValidatedField


class EmailAddress(ValidatedField):
    """Email address validator with interaction tracking."""

    @field_validator("value")
    @classmethod
    def validate_value(cls, v: str) -> str:
        return str(v)

    def set_value(self, new_value: str) -> "EmailAddress":
        clean_value = self._clean_value(new_value)
        touched = True if clean_value else self.touched
        return EmailAddress(value=clean_value, touched=touched, blurred=self.blurred)

    def mark_blurred(self) -> "EmailAddress":
        return EmailAddress(value=self.value, touched=self.touched, blurred=True)

    def is_valid(self) -> bool:
        if not self.value:
            return False
        if "@" not in self.value:
            return False
        parts = self.value.split("@")
        if len(parts) != 2:
            return False
        local_part, domain = parts
        if not local_part or not domain:
            return False
        return "." in domain

    def _clean_value(self, new_value: str) -> str:
        return new_value.strip().lower()
