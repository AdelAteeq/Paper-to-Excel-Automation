# Paper-to-Excel Automation

**Domain:** Business Automation · **Status:** Prototype; real-invoice OCR validation pending

A Python workflow that extracts invoice numbers, dates and totals from Arabic and English invoice images and saves structured records to Excel.

## Technologies

Python · EasyOCR · OpenCV · OpenPyXL · Regular Expressions

## Architecture

```text
Invoice image → OCR → Parser → Required-field checks
                             → Duplicate check → Excel
```

The duplicate check compares invoice numbers against existing workbook rows. Records with missing required fields are not saved.

## Repository Contents

| File | Purpose |
| --- | --- |
| [main.py](main.py) | OCR, validation, duplicate checks and workbook output |
| [parser.py](parser.py) | Invoice field extraction |
| [test_parser.py](test_parser.py) | Arabic and English sample parser checks |
| [ocr_test.py](ocr_test.py) | OCR development test |
| [requirements.txt](requirements.txt) | Python dependencies |
| invoices/ | Local input images |
| output/ | Generated workbook |

## Getting Started

```bash
git clone https://github.com/AdelAteeq/Paper-to-Excel-Automation.git
cd Paper-to-Excel-Automation
python -m venv .venv
```

Activate the environment (`.venv\Scripts\activate` on Windows or `source .venv/bin/activate` on Linux/macOS), then:

```bash
pip install -r requirements.txt
python main.py
```

Enter an image path such as `invoices/invoice.jpg`. Accepted records are saved to `output/records.xlsx`.

## Results & Validation

```bash
python test_parser.py
```

The current sample script prints extracted fields for Arabic and English examples. It does not contain automated assertions.

OCR integration, workbook output and basic checks are implemented. Real-invoice OCR accuracy has not yet been established.

## Limitations & Next Steps

- Add assertion-based tests and representative synthetic invoice fixtures.
- Measure field-level OCR accuracy and handle confidence scores.
- Support more layouts, line items, batch processing and better error handling.
- Improve duplicate identification for invoices from different suppliers.
- Keep real invoices and financial records out of public repositories.

## Author

[Adel Bin Ateeq](https://github.com/AdelAteeq)
