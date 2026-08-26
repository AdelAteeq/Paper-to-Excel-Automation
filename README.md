# Paper-to-Excel Automation

A Python automation project that extracts invoice data from images and saves structured information into Excel.

## Features

- OCR using EasyOCR
- Arabic and English invoice support
- Extracts invoice number, date, and total amount
- Validates extracted data before saving
- Prevents duplicate invoices
- Automatically saves data to Excel
- Supports different invoice formats using pattern matching

## Project Structure

```text
Paper-to-Excel-Automation/
├── main.py
├── parser.py
├── test_parser.py
├── requirements.txt
├── README.md
├── .gitignore
├── invoices/
└── output/
```

## How It Works

```text
Invoice Image
      ↓
   EasyOCR
      ↓
Extracted Text
      ↓
    Parser
      ↓
  Validation
      ↓
Duplicate Check
      ↓
    Excel
```

## Installation

Create a virtual environment:

```bash
python -m venv .venv
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the program:

```bash
python main.py
```

Enter the path to an invoice image:

```text
invoices/invoice.jpg
```

The extracted invoice data will automatically be saved to:

```text
output/records.xlsx
```

## Testing

Run the parser test:

```bash
python test_parser.py
```

The parser currently supports Arabic and English invoice formats.

## Current Status

- Excel automation: Working
- Arabic parser: Working
- English parser: Working
- Data validation: Working
- Duplicate detection: Working
- OCR integration: Implemented
- Real invoice OCR testing: Pending

## Future Improvements

- Improve Arabic OCR accuracy
- Extract individual invoice items
- Support more invoice formats
- Add OCR confidence scoring
- Batch process multiple invoices
- Add a simple user interface
- Improve error handling

## Technologies

- Python
- EasyOCR
- OpenCV
- OpenPyXL
- Regular Expressions (Regex)