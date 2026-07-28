from pathlib import Path
import re

PROJECT_FOLDER = Path(__file__).parent
INPUT_FOLDER = PROJECT_FOLDER / "reddit_raw"
OUTPUT_FOLDER = PROJECT_FOLDER / "reddit_threads"
COMBINED_FILE = PROJECT_FOLDER / "all_threads.txt"


def clean_text(text: str) -> str:
    text = text.replace("\r\n", "\n").replace("\r", "\n")

    cleaned_lines = []
    previous_line = None

    for line in text.splitlines():
        line = re.sub(r"\s+", " ", line).strip()

        if not line:
            if cleaned_lines and cleaned_lines[-1] != "":
                cleaned_lines.append("")
            continue

        if line == previous_line:
            continue

        cleaned_lines.append(line)
        previous_line = line

    return "\n".join(cleaned_lines).strip()


def main():
    INPUT_FOLDER.mkdir(exist_ok=True)
    OUTPUT_FOLDER.mkdir(exist_ok=True)

    input_files = sorted(INPUT_FOLDER.glob("*.txt"))

    if not input_files:
        print("Keine TXT-Dateien im Ordner 'reddit_raw' gefunden.")
        print("Speichere zuerst mindestens einen Reddit-Thread dort ab.")
        return

    combined_threads = []

    for number, input_file in enumerate(input_files, start=1):
        raw_text = input_file.read_text(
            encoding="utf-8",
            errors="replace"
        )

        cleaned_text = clean_text(raw_text)

        if not cleaned_text:
            print(f"Übersprungen, weil leer: {input_file.name}")
            continue

        output_file = OUTPUT_FOLDER / input_file.name

        header = (
            f"THREAD {number}\n"
            f"QUELLDATEI: {input_file.name}\n"
            f"{'=' * 70}\n\n"
        )

        final_text = header + cleaned_text + "\n"

        output_file.write_text(final_text, encoding="utf-8")
        combined_threads.append(final_text)

        print(f"Verarbeitet: {input_file.name}")

    if combined_threads:
        separator = "\n\n" + "#" * 80 + "\n\n"

        COMBINED_FILE.write_text(
            separator.join(combined_threads),
            encoding="utf-8"
        )

        print()
        print(f"Fertig: {len(combined_threads)} Threads verarbeitet.")
        print("Gesamtdatei erstellt: all_threads.txt")


if __name__ == "__main__":
    main()