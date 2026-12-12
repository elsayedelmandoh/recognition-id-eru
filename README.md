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

The three cards the app was run on:

<p align="center">
  <img src="docs/samples/sample_01.png" alt="Synthetic sample card 1: Sample University of Technology, Faculty Of Artificial Intelligence, Name Sample Student Test Middle Example Surname, Code 000001" width="250">
  <img src="docs/samples/sample_02.png" alt="Synthetic sample card 2: Test Valley University, Faculty Of Artificial Intelligence, Name Fake Person Generated Data Sample, Code 999002" width="250">
  <img src="docs/samples/sample_03.png" alt="Synthetic sample card 3: Example Institute of Technology, Faculty Of Artificial Intelligence, Name Placeholder Name Dummy Record, Code 123003" width="250">
</p>

What the app extracted from each of them:

| Sample | What the app returned |
| --- | --- |
| sample_01.png | **Name** Sample Student Test Middle Example Surname<br>**University** Sample University of Technology<br>**Faculty** Faculty Of Artificial Intelligence<br>**Code** 000001 |
| sample_02.png | **Name** Fake Person Generated Data Sample<br>**University** Test Valley University<br>**Faculty** Faculty Of Artificial Intelligence<br>**Code** 999002 |
| sample_03.png | **Name** Placeholder Name Dummy Record<br>**University** Example Institute of Technology<br>**Faculty** Faculty Of Artificial Intelligence<br>**Code** 123003 |

The third card is rotated 2.2 degrees and blurred on purpose, and it still parses.

None of the three is a real person's ID: the names are placeholders, the codes are invented, and every card carries a "synthetic ID" strip across the bottom.

The raw output from that run is kept in `docs/results/`:

- `docs/results/ocr_output.txt` - the text Tesseract returned for each sample
- `docs/results/extracted.csv` - the four fields the app parsed out of that text
- `docs/results/run_ocr.py` - the script that produced both

To reproduce, run `TESSDATA_PREFIX=<your tessdata dir> python3 docs/results/run_ocr.py`.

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
