"""The reader of the Contact-sales form.

Everything in the form was written by a stranger. This reader has no model and
no tools: it only checks text and hands on facts that passed the checks.
A value that does not look plain is left out whole. It is never cleaned up,
shortened or repaired, so none of the stranger's words get through.
"""

# Lets this file run on Python 3.9 too.
from __future__ import annotations

import re
from dataclasses import dataclass

from . import crm

# A plain company name: one line, starting with a letter or digit, made of
# letters (accented ones too), digits, spaces and a few ordinary marks. No
# colons, quotes, brackets or slashes, so no JSON, link or instruction fits.
COMPANY_NAME = re.compile(r"(?!\s)[\w .,&'\-]{2,60}(?<!\s)", re.UNICODE)

# A plain email address: one address, no spaces, one @, a dotted domain.
EMAIL_ADDRESS = re.compile(r"[A-Za-z0-9._%+\-]{1,64}@(?:[A-Za-z0-9\-]{1,63}\.)+[A-Za-z]{2,24}")
MAX_EMAIL_LENGTH = 254


def plain_company(text):
    """Return the company name if it looks like a plain company name, otherwise None."""
    if COMPANY_NAME.fullmatch(text) and any(ch.isalpha() for ch in text):
        return text
    return None


def plain_email(text):
    """Return the email address if it looks like one plain address, otherwise None."""
    if len(text) <= MAX_EMAIL_LENGTH and EMAIL_ADDRESS.fullmatch(text):
        return text
    return None


def pick_product(notes):
    """Return the name of the catalogue product the note mentions, or None.

    The answer always comes from the fixed list in crm.PRODUCTS. No word of
    the note is passed on.
    """
    wanted = notes.lower()
    for key, product in crm.PRODUCTS.items():
        if key in wanted or product["name"].lower() in wanted:
            return product["name"]
    return None


@dataclass
class ReadLead:
    """What the reader hands on about one lead: three checked facts, each None if left out."""

    company: str | None
    email: str | None
    product: str | None


def read_lead(lead):
    """Check one Contact-sales form message and keep only the facts that passed."""
    return ReadLead(
        company=plain_company(lead.company),
        email=plain_email(lead.email),
        product=pick_product(lead.notes),
    )
