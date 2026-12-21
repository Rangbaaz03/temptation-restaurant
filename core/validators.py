"""Reusable field validators for TEMPTATION forms."""

import re
from django.core.exceptions import ValidationError

_MOBILE_RE = re.compile(r"^(?:\+91|91|0)?([6-9]\d{9})$")
_LANDLINE_RE = re.compile(r"^0\d{2,4}\d{6,8}$")
_PINCODE_RE = re.compile(r"^[1-9]\d{5}$")
_NAME_RE = re.compile(r"^[A-Za-z][A-Za-z\s.'-]*$")


def validate_phone_number(value, allow_landline=False):
    """Validate and normalize an Indian mobile (or optional landline) phone number."""
    if value is None:
        return value
    raw = value.strip()
    if not raw:
        return ""

    if not re.fullmatch(r"[\d\s+\-()]+", raw):
        raise ValidationError("Phone number can only contain digits, spaces, '+', or '-'.")

    cleaned = re.sub(r"[\s\-()]+", "", raw)
    mobile_match = _MOBILE_RE.match(cleaned)
    if mobile_match:
        digits = mobile_match.group(1)
        if len(set(digits)) == 1:
            raise ValidationError("Please enter a valid 10-digit mobile number.")
        return digits

    if allow_landline and _LANDLINE_RE.match(cleaned) and 10 <= len(cleaned) <= 12:
        return cleaned

    raise ValidationError("Enter a valid 10-digit Indian mobile number (starting with 6-9).")


def validate_pincode(value):
    """Validate a 6-digit Indian postal pincode."""
    raw = (value or "").strip()
    if not _PINCODE_RE.match(raw):
        raise ValidationError("Enter a valid 6-digit pincode (e.g. 110001).")
    return raw


def validate_person_name(value, field_label="Name"):
    """Validate that a person or city name contains letters and no digits."""
    raw = (value or "").strip()
    if len(raw) < 2:
        raise ValidationError(f"{field_label} must be at least 2 characters long.")
    if not _NAME_RE.match(raw):
        raise ValidationError(f"{field_label} should only contain letters and spaces (no numbers).")
    return raw
