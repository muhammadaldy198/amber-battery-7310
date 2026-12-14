import os

LINE = "I'm at 3% and you're reading horoscopes with the charger touching your leg."
OUTPUT_DIR = "/output"

def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    output_path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(output_path, "w") as f:
        f.write(LINE)
    print(LINE)

if __name__ == "__main__":
    main()
