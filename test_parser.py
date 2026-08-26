from parser import extract_invoice_data


# English invoice test
english_invoice = [
    "AL NOOR MARKET",
    "Invoice No: A1055",
    "Date: 27-08-2026",
    "Water",
    "Pepsi",
    "Grand Total: 25.50 SAR"
]

# Arabic invoice test
arabic_invoice = [
    "متجر النور",
    "رقم الفاتورة: 5821",
    "التاريخ: 27/08/2026",
    "مياه",
    "بيبسي",
    "الإجمالي: 145.50 ريال"
]


print("=== English Test ===")
english_result = extract_invoice_data(english_invoice)

print("Invoice Number:", english_result["invoice_number"])
print("Date:", english_result["date"])
print("Total:", english_result["total"])


print("\n=== Arabic Test ===")
arabic_result = extract_invoice_data(arabic_invoice)

print("Invoice Number:", arabic_result["invoice_number"])
print("Date:", arabic_result["date"])
print("Total:", arabic_result["total"])