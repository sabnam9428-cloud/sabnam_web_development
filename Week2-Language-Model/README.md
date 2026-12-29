# Week 2: Character-Level Language Model

## 1. Project Overview

This project implements a **Character-Level Bigram Language Model** using Python and PyTorch.

The model learns character-to-character patterns from a text dataset and generates new names based on learned patterns.

This project demonstrates the basic working principles of language models, including character-level tokenization, vocabulary creation, text encoding and decoding, next-character prediction, model training and text generation.

## 2. Technologies Used

- Python 3.12
- PyTorch
- NumPy
- Pandas
- Matplotlib
- Jupyter Notebook

## 3. Project Features

- Text dataset preparation and preprocessing.
- Character-level tokenization.
- Character vocabulary creation.
- Text encoding and decoding.
- Training and validation data splitting.
- Bigram language model implementation.
- Model training using PyTorch.
- Training and validation loss calculation.
- Loss curve visualization.
- Text generation before and after training.
- Saving the trained model and generated samples.

## 4. Project Structure

```text
Week2-Language-Model/
│
├── dataset/
│   ├── input.txt
│   ├── train.txt
│   ├── val.txt
│   └── yob2023.txt
│
├── notebooks/
│   └── language_model.ipynb
│
├── models/
│   └── bigram_model.pth
│
├── results/
│   ├── training_losses.csv
│   ├── loss_curve.png
│   └── generated_samples.txt
│
├── src/
│   ├── __init__.py
│   ├── dataset.py
│   ├── model.py
│   ├── train.py
│   └── generate.py
│
├── README.md
├── requirements.txt
└── .gitignore
```

## 5. How to Run the Project

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the project folder

```bash
cd Week2-Language-Model
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Train the model

```bash
python -m src.train
```

### Step 5: Generate names

```bash
python -m src.generate
```

Generated samples will be saved in:

`results/generated_samples.txt`

## 6. Training Results

The model was trained for 3,000 steps.

| Metric | Result |
|---|---:|
| Training steps | 3,000 |
| Final training loss | 1.8269 |
| Final validation loss | 4.5442 |
| Vocabulary size | 24 |

The training loss decreased during training, while validation loss increased. This indicates overfitting, likely due to the very small experimental dataset.

## 7. Generated Samples

### Before Training

- acag
- anodgbumsjbmc
- ahwvtjvhue
- atdckkyvi
- arpjhhpnkob

### After Training

- as
- b
- chas
- der
- meman
- ranryanrolllo
- sa
- var
- ksoan
- naldahan

These samples demonstrate how the model generates character sequences before and after learning from the dataset.

## 8. Concepts Learned

Through this project, I learned:

1. Preparing and processing text datasets.
2. Character-level tokenization.
3. Creating vocabulary mappings.
4. Encoding and decoding text.
5. Splitting datasets into training and validation sets.
6. Understanding bigram language models.
7. Next-character prediction.
8. Training and validation loss.
9. Sampling generated text.
10. The basic concept of self-attention in modern language models.

## 9. Limitations and Future Improvements

- The current experimental dataset is very small.
- Generated names may not always be meaningful.
- Validation loss indicates overfitting.
- A larger dataset can improve generation quality.
- Future improvements can include larger language models, better sampling techniques and self-attention mechanisms.

## 10. Conclusion

This project provided practical experience in building a simple character-level language model using PyTorch.

It helped demonstrate how a language model learns patterns from text and generates new character sequences through next-character prediction.

---

**Project:** Assignment 2 – Generative AI & LLM Development

**Week:** 2 – Creating a Small Language Model