import tiktoken

MODEL_ENCODINGS = {
    "gpt-3.5-turbo": "cl100k_base",
    "claude-3-sonnet": "cl100k_base",
    "gemini-pro": "cl100k_base"
}

SUPPORTED_MODELS = list(MODEL_ENCODINGS.keys())

def count_tokens(text, model):
    encoding = tiktoken.get_encoding(MODEL_ENCODINGS.get(model, "cl100k_base"))
    return len(encoding.encode(text))

def main():
    print("--- Available LLM Models ---")
    for i, model in enumerate(SUPPORTED_MODELS, 1):
        print(f"{i}. {model}")

    while True:
        try:
            choice = int(input("\nSelect a model (enter number): "))
            if 1 <= choice <= len(SUPPORTED_MODELS):
                selected_model = SUPPORTED_MODELS[choice - 1]
                break
            else:
                print("Invalid choice.")
        except ValueError:
            print("Please enter a number.")

    text = input("\nEnter the text to count tokens for: ")

    token_count = count_tokens(text, selected_model)

    print("\n--- Token Count Result ---")
    print(f"Model: {selected_model}")
    print(f"Token Count: {token_count}")

if __name__ == "__main__":
    main()
