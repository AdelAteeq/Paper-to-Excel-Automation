import re


def extract_invoice_data(texts):
    full_text = " ".join(texts)

    data = {
        "invoice_number": None,
        "date": None,
        "total": None
    }

    # -------------------------
    # Invoice Number
    # -------------------------

    invoice_patterns = [
        # English
        r"invoice\s*(?:no|number|#)?[:\s]*([A-Za-z0-9-]+)",
        r"receipt\s*(?:no|number|#)?[:\s]*([A-Za-z0-9-]+)",

        # Arabic
        r"رقم\s*الفاتورة\s*[:\-]?\s*([A-Za-z0-9\u0660-\u0669-]+)",
        r"رقم\s*الإيصال\s*[:\-]?\s*([A-Za-z0-9\u0660-\u0669-]+)"
    ]

    for pattern in invoice_patterns:
        match = re.search(pattern, full_text, re.IGNORECASE)

        if match:
            data["invoice_number"] = match.group(1)
            break

    # -------------------------
    # Date
    # -------------------------

    date_patterns = [
        r"\b\d{2}/\d{2}/\d{4}\b",
        r"\b\d{2}-\d{2}-\d{4}\b",
        r"\b\d{4}-\d{2}-\d{2}\b",

        # Arabic numbers
        r"[\u0660-\u0669]{2}/[\u0660-\u0669]{2}/[\u0660-\u0669]{4}"
    ]

    for pattern in date_patterns:
        match = re.search(pattern, full_text)

        if match:
            data["date"] = match.group(0)
            break

    # -------------------------
    # Total
    # -------------------------

    total_patterns = [
        # English
        r"(?:grand\s*total|total)\s*[:\-]?\s*(?:SAR\s*)?(\d+(?:\.\d{1,2})?)",

        # Arabic
        r"(?:الإجمالي|المجموع|الاجمالي)\s*[:\-]?\s*(\d+(?:\.\d{1,2})?)",

        # Arabic numbers
        r"(?:الإجمالي|المجموع|الاجمالي)\s*[:\-]?\s*([\u0660-\u0669]+(?:[.,٫][\u0660-\u0669]+)?)"
    ]

    for pattern in total_patterns:
        match = re.search(pattern, full_text, re.IGNORECASE)

        if match:
            data["total"] = match.group(1)
            break

    return data