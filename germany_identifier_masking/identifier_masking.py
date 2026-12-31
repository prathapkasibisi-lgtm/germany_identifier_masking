import re


# Email addresses are easy to spot because they have an @ sign and a domain.
EMAIL_PATTERN = re.compile(
    r"\b[A-Z0-9.!#$%&'*+/=?^_`{|}~-]+@"
    r"[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?"
    r"(?:\.[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?)+\b",
    re.IGNORECASE,
)

# A German tax ID has 11 digits. I have kept the label in the pattern so
# that ordinary 11-digit values in scientific text are less likely to be
# removed by mistake.
TAX_ID_PATTERN = re.compile(
    r"\b(?:Steuer[\s-]*(?:ID|Identifikationsnummer)|"
    r"steuerliche\s+Identifikationsnummer|Tax\s*ID|IdNr)"
    r"\b[^\d]{0,35}"
    r"([1-9]\d(?:[ .-]?\d){9})\b",
    re.IGNORECASE,
)

# The usual KVNR shape is one letter followed by nine digits.
# The label is required here for the same reason as the tax ID.
KVNR_PATTERN = re.compile(
    r"\b(?:KVNR|Krankenversichertennummer|"
    r"Versicherten[\s-]*Nr\.?|Health\s+Insurance\s+Number)"
    r"\s*[:=#-]?\s*"
    r"([A-Z](?:[ .-]?\d){9})\b",
    re.IGNORECASE,
)

# Phone numbers are only picked up when the text gives a phone-related clue.
# This keeps the detector from treating every long number as a phone number.
PHONE_PATTERN = re.compile(
    r"\b(?:Telefon(?:nummer)?|Mobil|Handy|Phone(?:\s+number)?|"
    r"Call\s+me\s+at|Contact)\b[^\d+]{0,15}"
    r"((?:\+49|0049|0)\s*(?:\(?0\)?[\s./-]*)?"
    r"(?:\d[\s./()-]*){6,14}\d)\b",
    re.IGNORECASE,
)


def mask_sensitive_data(text):
    """Replace recognised personal-data patterns with [MASKED]."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")

    # Mask email addresses first. The other patterns use labels to find
    # the value that follows the label.
    text = EMAIL_PATTERN.sub("[MASKED]", text)

    for pattern in (TAX_ID_PATTERN, KVNR_PATTERN, PHONE_PATTERN):
        text = pattern.sub(
            lambda match: (
                match.group(0)[:match.start(1) - match.start(0)]
                + "[MASKED]"
            ),
            text,
        )

    return text


def contains_sensitive_data(text):
    """Return True if the text would be changed by the masking function."""
    return mask_sensitive_data(text) != text
