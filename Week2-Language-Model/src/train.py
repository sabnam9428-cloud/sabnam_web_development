import torch
import torch.nn.functional as F
import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path

from src.dataset import prepare_data
from src.model import BigramLanguageModel


# -----------------------------
# PROJECT CONFIGURATION
# -----------------------------

DATA_PATH = "dataset/input.txt"

MODEL_DIR = Path("models")
RESULT_DIR = Path("results")

MODEL_DIR.mkdir(exist_ok=True)
RESULT_DIR.mkdir(exist_ok=True)

BATCH_SIZE = 32
MAX_STEPS = 3000
EVAL_INTERVAL = 300
LEARNING_RATE = 0.01

DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

torch.manual_seed(42)


# -----------------------------
# LOAD DATASET
# -----------------------------

text, stoi, itos, train_data, val_data = prepare_data(DATA_PATH)

vocab_size = len(stoi)

print("Dataset loaded successfully!")
print("Total characters:", len(text))
print("Vocabulary size:", vocab_size)
print("Training data:", len(train_data))
print("Validation data:", len(val_data))
print("Device:", DEVICE)


# -----------------------------
# BATCH GENERATION
# -----------------------------

def get_batch(split):

    data = train_data if split == "train" else val_data

    if len(data) <= 1:
        raise ValueError("Dataset is too small for batching.")

    max_start = len(data) - 1

    ix = torch.randint(
        max_start,
        (BATCH_SIZE,)
    )

    x = torch.stack([
        data[i:i + 1] for i in ix
    ]).to(DEVICE)

    y = torch.stack([
        data[i + 1:i + 2] for i in ix
    ]).to(DEVICE)

    return x, y


# -----------------------------
# EVALUATE MODEL
# -----------------------------

@torch.no_grad()
def estimate_loss(model):

    model.eval()

    results = {}

    for split in ["train", "val"]:

        losses = []

        for _ in range(100):

            xb, yb = get_batch(split)

            logits, loss = model(xb, yb)

            losses.append(loss.item())

        results[split] = sum(losses) / len(losses)

    model.train()

    return results


# -----------------------------
# CREATE MODEL
# -----------------------------

model = BigramLanguageModel(vocab_size).to(DEVICE)

optimizer = torch.optim.AdamW(
    model.parameters(),
    lr=LEARNING_RATE
)


# -----------------------------
# TRAINING LOOP
# -----------------------------

training_steps = []
train_losses = []
val_losses = []

for step in range(MAX_STEPS):

    if step % EVAL_INTERVAL == 0 or step == MAX_STEPS - 1:

        losses = estimate_loss(model)

        training_steps.append(step)
        train_losses.append(losses["train"])
        val_losses.append(losses["val"])

        print(
            f"Step {step}: "
            f"Train Loss = {losses['train']:.4f}, "
            f"Validation Loss = {losses['val']:.4f}"
        )

    xb, yb = get_batch("train")

    logits, loss = model(xb, yb)

    optimizer.zero_grad(set_to_none=True)

    loss.backward()

    optimizer.step()


# -----------------------------
# SAVE TRAINED MODEL
# -----------------------------

torch.save(
    {
        "model_state_dict": model.state_dict(),
        "vocab_size": vocab_size,
        "stoi": stoi,
        "itos": itos,
        "max_steps": MAX_STEPS
    },
    MODEL_DIR / "bigram_model.pth"
)

print("\nModel saved successfully!")


# -----------------------------
# SAVE LOSS RESULTS
# -----------------------------

df = pd.DataFrame({
    "step": training_steps,
    "training_loss": train_losses,
    "validation_loss": val_losses
})

df.to_csv(
    RESULT_DIR / "training_losses.csv",
    index=False
)

print("Loss results saved!")


# -----------------------------
# PLOT LOSS CURVE
# -----------------------------

plt.figure(figsize=(10, 5))

plt.plot(
    training_steps,
    train_losses,
    label="Training Loss"
)

plt.plot(
    training_steps,
    val_losses,
    label="Validation Loss"
)

plt.xlabel("Training Steps")
plt.ylabel("Loss")

plt.title("Bigram Language Model Training")

plt.legend()
plt.grid(True)

plt.savefig(
    RESULT_DIR / "loss_curve.png",
    dpi=300
)

plt.show()

print("Training completed successfully!")