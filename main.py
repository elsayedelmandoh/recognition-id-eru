import streamlit as st
from PIL import Image
import pytesseract
import os
import pandas as pd

# Tesseract data directory: taken from TESSDATA_PREFIX when it is set, otherwise
# the Windows default this project was first written against.
TESSDATA_DIR = os.environ.get("TESSDATA_PREFIX", "C:/Program Files/Tesseract-OCR/tessdata")
os.environ["TESSDATA_PREFIX"] = TESSDATA_DIR

LANG = "ind"


def extract_text(img_pro):
    if os.path.isdir(TESSDATA_DIR):
        config = f'--tessdata-dir "{TESSDATA_DIR}"'
    else:
        config = ""
    return pytesseract.image_to_string(img_pro, lang=LANG, config=config)


def parse_fields(text):
    sections = {}
    lines = text.split('\n')
    current_section = ''

    i = 1
    for line in lines:
        if line.strip() == "":
            continue

        if "Name" in line:
            current_section = "section_3"

        elif "Code" in line:
            current_section = "section_6"

        else:
            current_section = f"section_{i}"

        sections[current_section] = line.strip()
        i += 1

    print(sections)
    university = sections.get('section_1', '')
    faculty = sections.get('section_2', '')
    name = sections.get('section_3', '')[7:] + ' ' + sections.get('section_4', '') + ' ' + sections.get('section_5', '')
    id = sections.get('section_6', '')[6:]

    return name, university, faculty, id


def process_image(img_pro):
    return parse_fields(extract_text(img_pro))


def main():
    st.title("Recogniton ID ERU")

    uploaded_image = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"])
    image_preview = st.empty()

    if uploaded_image is not None:
        img_pro = Image.open(uploaded_image)
        image_preview.image(img_pro, caption="Uploaded Image", use_column_width=True)

        if st.button("Process Image"):
            name, university, faculty, id = process_image(img_pro)

            data = {
                "Name": [name],
                "University": [university],
                "Faculty": [faculty],
                "ID": [id]
            }
            df = pd.DataFrame(data)

            # Display DataFrame
            st.write("Processed Results:")
            st.dataframe(df)

if __name__ == "__main__":
    main()
