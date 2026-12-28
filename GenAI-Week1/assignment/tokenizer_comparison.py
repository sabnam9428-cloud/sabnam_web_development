
"""
WriteGenius AI
Assignment 2: Tokenizer Comparison

Compare:
1. BPE
2. WordPiece
3. SentencePiece
"""

from transformers import AutoTokenizer
import pandas as pd

# Same corpus for all three tokenizers
CORPUS = """
Generative Artificial Intelligence is changing the world.
Language models can generate text, explain code and answer questions.
Tokenization converts text into smaller units called tokens.
Different tokenizers divide the same sentence differently.
Python is a popular programming language for Artificial Intelligence.
WriteGenius AI is an intelligent writing assistant.
"""

TOKENIZERS = {
    "BPE": "gpt2",
    "WordPiece": "bert-base-uncased",
    "SentencePiece": "google/flan-t5-small"
}


def compare_tokenizers():

    results = []

    print("=" * 65)
    print("          TOKENIZER COMPARISON")
    print("=" * 65)

    for tokenizer_type, model_name in TOKENIZERS.items():

        print(f"\nLoading {tokenizer_type} tokenizer...")

        tokenizer = AutoTokenizer.from_pretrained(model_name)

        encoded = tokenizer(
            CORPUS,
            add_special_tokens=False
        )

        tokens = tokenizer.convert_ids_to_tokens(
            encoded["input_ids"]
        )

        results.append({
            "Tokenizer": tokenizer_type,
            "Model": model_name,
            "Total Tokens": len(tokens),
            "Sample Tokens": " ".join(tokens[:20])
        })

        print("Tokenizer:", tokenizer_type)
        print("Model:", model_name)
        print("Total tokens:", len(tokens))
        print("Sample tokens:", tokens[:20])

    df = pd.DataFrame(results)

    print("\n\nFINAL COMPARISON TABLE")
    print(df.to_string(index=False))

    df.to_csv(
        "tokenizer_results.csv",
        index=False
    )

    print("\nResults saved to tokenizer_results.csv")

    print("\nOBSERVATIONS")
    print("1. BPE combines frequent character sequences.")
    print("2. WordPiece uses subword vocabulary segmentation.")
    print("3. SentencePiece works directly on raw text.")
    print("4. Different tokenizers may produce different token counts.")
    print("5. Token count depends on vocabulary and preprocessing.")


if __name__ == "__main__":
    compare_tokenizers()
