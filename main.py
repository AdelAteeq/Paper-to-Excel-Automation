import os
import easyocr

from openpyxl import Workbook, load_workbook
from parser import extract_invoice_data


EXCEL_FILE = os.path.join("output", "records.xlsx")


def read_invoice(image_path):
    reader = easyocr.Reader(["ar", "en"])

    results = reader.readtext(image_path)

    texts = []

    for result in results:
        text = result[1]
        texts.append(text)

    return texts


def validate_invoice_data(invoice_data):
    missing_fields = []

    if not invoice_data["invoice_number"]:
        missing_fields.append("Invoice Number")

    if not invoice_data["date"]:
        missing_fields.append("Date")

    if not invoice_data["total"]:
        missing_fields.append("Total")

    return missing_fields


def invoice_exists(invoice_number):
    if not os.path.exists(EXCEL_FILE):
        return False

    workbook = load_workbook(EXCEL_FILE)
    sheet = workbook.active

    for row in sheet.iter_rows(min_row=2, values_only=True):
        existing_invoice_number = row[0]

        if str(existing_invoice_number) == str(invoice_number):
            return True

    return False


def save_to_excel(invoice_data):
    os.makedirs("output", exist_ok=True)

    if os.path.exists(EXCEL_FILE):
        workbook = load_workbook(EXCEL_FILE)
        sheet = workbook.active

    else:
        workbook = Workbook()
        sheet = workbook.active
        sheet.title = "Invoices"

        sheet.append([
            "Invoice Number",
            "Date",
            "Total"
        ])

    sheet.append([
        invoice_data["invoice_number"],
        invoice_data["date"],
        invoice_data["total"]
    ])

    workbook.save(EXCEL_FILE)


def main():
    print("=== Invoice Automation System ===")

    image_path = input("Enter invoice image path: ").strip('"')

    if not os.path.exists(image_path):
        print("Error: Image not found.")
        return

    print("\nReading invoice...")

    texts = read_invoice(image_path)

    print("\n--- OCR Text ---")

    for text in texts:
        print(text)

    invoice_data = extract_invoice_data(texts)

    print("\n--- Extracted Data ---")
    print("Invoice Number:", invoice_data["invoice_number"])
    print("Date:", invoice_data["date"])
    print("Total:", invoice_data["total"])

    missing_fields = validate_invoice_data(invoice_data)

    if missing_fields:
        print("\nWARNING: Missing data:")

        for field in missing_fields:
            print("-", field)

        print("\nInvoice was NOT saved.")
        return

    if invoice_exists(invoice_data["invoice_number"]):
        print("\nWARNING: Invoice already exists.")
        print("Invoice was NOT saved again.")
        return

    save_to_excel(invoice_data)

    print("\nSaved successfully to:")
    print(EXCEL_FILE)


if __name__ == "__main__":
    main()