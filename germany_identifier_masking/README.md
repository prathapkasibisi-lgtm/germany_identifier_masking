# Germany identifier masking

This is my solution for task AI-EVAL-02-01. The aim is to catch a few common
German personal-data patterns before text is passed to an AI model, without
removing scientific values that only happen to look like long numbers.

## What I included

- German tax ID-style numbers (Steuer-ID)
- German health insurance number-style values (KVNR)
- German phone numbers
- Email addresses
- Examples that should stay untouched, including rs numbers, run IDs,
  file sizes, genome positions, sample IDs, hashes and other lab data

## Files

- `identifier_masking.py` contains the masking function.
- `test_identifier_masking.py` contains the 40 examples and the expected result
  for each one.
- `evaluate.py` calculates the basic evaluation metrics.

## Run it

You need Python and pytest. From this folder, run:

```bash
python -m pip install pytest
python -m pytest -v
python evaluate.py
```

## How it works

Email addresses are detected using a basic email pattern. Tax IDs and KVNRs
are only detected when a relevant label appears next to the value. Phone
numbers also need a phone-related word such as "Telefon", "Mobil" or "Handy".

I used the labels on purpose. A long number can be a file size, a read count,
a run number or a scientific value, so masking every number with the right
length would create too many false positives.

## Results

The evaluation script calculates accuracy, precision, recall and F1 score
from the 40 examples in the test file. The score is only for this small,
hand-picked set. It should not be treated as a measurement of how well the
function works on real-world data.

## Things this version cannot reliably tell apart

1. An unlabelled 11-digit number could be a tax ID or a scientific value.
2. A letter followed by nine digits could be a KVNR or a sample code.
3. A phone-shaped number could be a phone number or an internal lab reference.
4. A value with the right shape may still have an invalid check digit.
5. Unusual spacing, OCR mistakes or line breaks may cause a real identifier
   to be missed.
6. Phone numbers from other countries are not covered properly.
7. An email written in an obfuscated form may not be detected.
8. A scientific document might use words such as "tax ID" while discussing
   an example, which could cause a false positive.

## Limitations and next steps

This is a small pattern-based prototype. It does not implement the official
check-digit calculations for the German tax ID or KVNR, and it does not prove
that a matching value has actually been issued. A next step would be to add
the official validation rules and test against a much wider set of synthetic
scientific examples. The detector should also be tested on different phone
number formats and text with line breaks.

## Data and AI use

All examples in this project are fabricated for testing. No real person's
identifier or private dataset was used.

AI assistance was used while drafting and reviewing parts of the code and
test plan. I would review and explain the implementation before submitting it.
