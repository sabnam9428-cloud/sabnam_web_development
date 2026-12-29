
import torch
from pathlib import Path

from src.model import BigramLanguageModel


# ==========================================
# 1. PROJECT CONFIGURATION
# ==========================================

MODEL_PATH = Path("models/bigram_model.pth")
OUTPUT_DIR = Path("results")

OUTPUT_DIR.mkdir(exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "generated_samples.txt"

DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

torch.manual_seed(100)


# ==========================================
# 2. LOAD TRAINED MODEL
# ==========================================

if not MODEL_PATH.exists():
    raise FileNotFoundError(
        "Trained model not found! Run python -m src.train first."
    )

checkpoint = torch.load(
    MODEL_PATH,
    map_location=DEVICE,
    weights_only=True
)

stoi = checkpoint["stoi"]
itos = checkpoint["itos"]
vocab_size = checkpoint["vocab_size"]


# ==========================================
# 3. CREATE TRAINED MODEL
# ==========================================

trained_model = BigramLanguageModel(vocab_size).to(DEVICE)

trained_model.load_state_dict(
    checkpoint["model_state_dict"]
)

trained_model.eval()

print("\nModel loaded successfully!")


# ==========================================
# 4. TEXT GENERATION FUNCTION
# ==========================================

def generate_name(model, starter="a", max_tokens=12):

    starter = starter.lower()

    if not starter:
        raise ValueError("Starter cannot be empty.")

    if any(ch not in stoi for ch in starter):
        raise ValueError(
            f"Starter '{starter}' is not in the vocabulary."
        )

    context = torch.tensor(
        [[stoi[ch] for ch in starter]],
        dtype=torch.long,
        device=DEVICE
    )

    with torch.no_grad():

        generated = model.generate(
            context,
            max_new_tokens=max_tokens
        )

    result = "".join(
        itos[int(i)] for i in generated[0]
    )

    return result.split("\n", 1)[0].strip()


# ==========================================
# 5. GENERATION BEFORE TRAINING
# ==========================================

print("\n" + "=" * 50)
print("TEXT GENERATION BEFORE TRAINING")
print("=" * 50)

# Create a new randomly initialized model
untrained_model = BigramLanguageModel(vocab_size).to(DEVICE)

untrained_model.eval()

before_samples = []

for i in range(5):

    sample = generate_name(
        untrained_model,
        starter="a",
        max_tokens=12
    )

    before_samples.append(sample)

    print(f"{i + 1}. {sample}")


# ==========================================
# 6. GENERATION AFTER TRAINING
# ==========================================

print("\n" + "=" * 50)
print("TEXT GENERATION AFTER TRAINING")
print("=" * 50)

starters = [
    "a", "b", "c", "d", "m",
    "r", "s", "v", "k", "n"
]

# Keep only starters available in vocabulary
starters = [
    ch for ch in starters if ch in stoi
]

after_samples = []

for i, starter in enumerate(starters):

    sample = generate_name(
        trained_model,
        starter=starter,
        max_tokens=12
    )

    after_samples.append(sample)

    print(f"{i + 1}. {sample}")


# ==========================================
# 7. SAVE ALL GENERATED SAMPLES
# ==========================================

with open(OUTPUT_FILE, "w", encoding="utf-8") as file:

    file.write("CHARACTER-LEVEL TEXT GENERATOR\n")
    file.write("=" * 50 + "\n\n")

    file.write("PROJECT: SMALL BIGRAM LANGUAGE MODEL\n")
    file.write(f"DEVICE: {DEVICE}\n")
    file.write(f"VOCABULARY SIZE: {vocab_size}\n\n")

    file.write("BEFORE TRAINING\n")
    file.write("-" * 50 + "\n")

    for i, sample in enumerate(before_samples, 1):
        file.write(f"{i}. {sample}\n")

    file.write("\nAFTER TRAINING\n")
    file.write("-" * 50 + "\n")

    for i, sample in enumerate(after_samples, 1):
        file.write(f"{i}. {sample}\n")

    file.write("\nGENERATION SUMMARY\n")
    file.write("-" * 50 + "\n")

    file.write(
        f"Samples before training: {len(before_samples)}\n"
    )

    file.write(
        f"Samples after training: {len(after_samples)}\n"
    )

    file.write("Generation completed successfully!\n")


# ==========================================
# 8. FINAL STATUS
# ==========================================

print("\n" + "=" * 50)
print("GENERATION COMPLETED SUCCESSFULLY!")
print("=" * 50)

print("Before training samples:", len(before_samples))
print("After training samples:", len(after_samples))

print("Output saved at:", OUTPUT_FILE)

print("\nYou can now open results/generated_samples.txt")
