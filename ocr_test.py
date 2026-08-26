import easyocr

reader = easyocr.Reader(["en"])

result = reader.readtext("invoice.jpg")

for detection in result:
    text = detection[1]
    confidence = detection[2]

    print(f"{text} - Confidence: {confidence:.2f}")