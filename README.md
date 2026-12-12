# Recognition ID ERU

**Live demo:** https://elsayedelmandoh-national-id-card-recognition.hf.space

A Streamlit app that reads a student ID card from a photo and pulls the fields off it: name, university, faculty and card code. Tesseract OCR does the reading, and the extracted fields are shown as a table.

## Table of Contents

- [Overview](#overview)
- [Results](#results)
- [Setup](#setup)
- [Contributing](#contributing)
- [Author](#author)

## Overview

Recognition ID ERU is a Streamlit application that uses Tesseract OCR to extract information from ID card images. It processes the uploaded image, reads the text, and returns the name, university, faculty and card code in a Pandas DataFrame.

The parser is written for the layout of an Egyptian Russian University student card: a university line, a faculty line, the name across three lines, then the card code.

## Results

![The app after reading a synthetic sample card](docs/results/result_streamlit.png)

The app on `docs/samples/sample_01.png`: the uploaded card above, and below it the four fields it extracted, name, university, faculty and code.

The run was made on three synthetic cards built for this repo, in `docs/samples/`. None of them is a real person's ID: the names are placeholders, the codes are invented, and every card carries a "synthetic ID" strip across the bottom. The third sample is rotated and noisy on purpose.

The raw output from that run is kept in `docs/results/`:

- `docs/results/ocr_output.txt` - the text Tesseract returned for each sample
- `docs/results/extracted.csv` - the four fields the app parsed out of that text
- `docs/results/run_ocr.py` - the script that produced both

All three samples parse correctly, the rotated one included. To reproduce, run `TESSDATA_PREFIX=<your tessdata dir> python3 docs/results/run_ocr.py`.

## Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/elsayedelmandoh/recognition-id-eru.git
   ```
2. Enter the project directory:
   ```bash
   cd recognition-id-eru
   ```
3. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Install the Tesseract engine and the Indonesian language pack (`ind.traineddata`), which the app passes as `lang='ind'`, and point `TESSDATA_PREFIX` at your Tesseract data directory. The code falls back to `C:/Program Files/Tesseract-OCR/tessdata` when the variable is not set.
5. Run the app:
   ```bash
   streamlit run main.py
   ```

## Contributing

Contributions are welcome! If you have suggestions, improvements, or additional content to contribute, feel free to open issues, submit pull requests, or provide feedback.

## Author

Elsayed Elmandoh - NLP/LLM Engineer - [elsayedelmandoh.github.io](https://elsayedelmandoh.github.io/)
