import easyocr

reader = easyocr.Reader(['en'])

def extract_text(image_path):

    result = reader.readtext(image_path)

    extracted_text = ""

    for detection in result:
        extracted_text += detection[1] + "\n"

    return extracted_text