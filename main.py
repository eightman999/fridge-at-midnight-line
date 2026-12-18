import os


def main() -> None:
    text = "I opened the fridge for water, but the cheesecake lit up like a stage and my diet quietly left the theatre."
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
