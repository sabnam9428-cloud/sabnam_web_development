
from pathlib import Path
import torch


# ---------------------------------
# 1. LOAD TEXT DATASET
# ---------------------------------

def load_text(file_path):

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(
            f"Dataset file not found: {file_path}"
        )

    text = file_path.read_text(encoding="utf-8")

    if not text.strip():
        raise ValueError("Dataset file is empty!")

    return text


# ---------------------------------
# 2. CREATE CHARACTER VOCABULARY
# ---------------------------------

def create_vocabulary(text):

    chars = sorted(set(text))

    stoi = {ch: i for i, ch in enumerate(chars)}
    itos = {i: ch for i, ch in enumerate(chars)}

    return stoi, itos


# ---------------------------------
# 3. ENCODE TEXT
# ---------------------------------

def encode(text, stoi):

    return [stoi[ch] for ch in text]


# ---------------------------------
# 4. DECODE TEXT
# ---------------------------------

def decode(encoded, itos):

    return "".join(itos[i] for i in encoded)


# ---------------------------------
# 5. PREPARE TRAINING AND VALIDATION DATA
# ---------------------------------

def prepare_data(file_path, train_ratio=0.9):

    text = load_text(file_path)

    stoi, itos = create_vocabulary(text)

    encoded_text = torch.tensor(
        encode(text, stoi),
        dtype=torch.long
    )

    split_index = int(train_ratio * len(encoded_text))

    train_data = encoded_text[:split_index]
    val_data = encoded_text[split_index:]

    file_path = Path(file_path)

    train_text = decode(train_data.tolist(), itos)
    val_text = decode(val_data.tolist(), itos)

    # Save training data
    (file_path.parent / "train.txt").write_text(
        train_text,
        encoding="utf-8"
    )

    # Save validation data
    (file_path.parent / "val.txt").write_text(
        val_text,
        encoding="utf-8"
    )

    print("Dataset loaded successfully!")
    print("Vocabulary size:", len(stoi))
    print("Training characters:", len(train_data))
    print("Validation characters:", len(val_data))

    return text, stoi, itos, train_data, val_data
