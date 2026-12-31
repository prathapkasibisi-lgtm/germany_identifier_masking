import pytest

from identifier_masking import contains_sensitive_data, mask_sensitive_data


# These examples are made up for this exercise. They are not real personal
# records. The first 20 should be masked; the remaining 20 should be left alone.
CASES = [
    ("Steuer-ID: 12345678901", True),
    ("Meine Steuerliche Identifikationsnummer lautet 23456789012.", True),
    ("Tax ID (IdNr): 345 678 901 23", True),
    ("IdNr=456-789-012-34", True),
    ("KVNR: A123456789", True),
    ("Krankenversichertennummer: B234567890", True),
    ("Health insurance number: C345678901", True),
    ("Versicherten-Nr.: D456789012", True),
    ("Telefon: +49 30 12345678", True),
    ("Telefonnummer: 030 / 12345678", True),
    ("Mobil: +49 151 23456789", True),
    ("Handy: 0176 12345678", True),
    ("Contact: +49 (0) 89 1234567", True),
    ("Call me at 0049 40 12345678", True),
    ("Email: alex@example.invalid", True),
    ("Write to team.ops@example.org", True),
    ("Steuer-ID 56789012345", True),
    ("KVNR E567890123", True),
    ("E-Mail: test.user+lab@example.com", True),
    ("Phone number (DE): 0151-23456789", True),

    ("rs1234567 is the dbSNP reference.", False),
    ("The variant is rs987654321.", False),
    ("Run ID: RUN-2026-000123", False),
    ("Pipeline run 20261231000123 completed.", False),
    ("File size: 12345678901 bytes", False),
    ("Archive size is 12.4 GB (13,312,000,000 bytes).", False),
    ("Genome position: chr1:12345678", False),
    ("Variant at chr17:76543210 was reviewed.", False),
    ("Coordinates: 1:234567890-234568999", False),
    ("Read count: 12345678901 reads", False),
    ("Sample ID: DE-A123456789-X", False),
    ("WDL task ID: task-03012345678", False),
    ("SHA256: 12345678901234567890123456789012", False),
    ("Reference build: GRCh38; release 2026.1", False),
    ("The experiment ran for 49 hours.", False),
    ("Postal code: 10115", False),
    ("Server IP: 192.0.2.15", False),
    ("UUID: 550e8400-e29b-41d4-a716-446655440000", False),
    ("Sequencing depth: 30x; coverage: 98.7%.", False),
    ("Chromosome 12 has 133275309 bases.", False),
]


@pytest.mark.parametrize("text, should_mask", CASES)
def test_detection(text, should_mask):
    assert contains_sensitive_data(text) is should_mask


@pytest.mark.parametrize(
    "text, expected",
    [
        ("Steuer-ID: 12345678901", "Steuer-ID: [MASKED]"),
        ("KVNR: A123456789", "KVNR: [MASKED]"),
        ("Email: alex@example.invalid", "Email: [MASKED]"),
        ("Telefon: +49 30 12345678", "Telefon: [MASKED]"),
        ("rs1234567 is a variant", "rs1234567 is a variant"),
    ],
)
def test_masking_keeps_the_rest_of_the_text(text, expected):
    assert mask_sensitive_data(text) == expected


def test_non_string_input_is_rejected():
    with pytest.raises(TypeError):
        mask_sensitive_data(12345)
