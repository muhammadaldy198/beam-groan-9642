import os

SENTENCE = (
    "Sorry, Dana, we wedged ourselves under the door Tuesday to hold "
    "the house up, Mrs Alvarez heard the beams groan, and we are load-bearing now."
)


def main() -> None:
    assert 105 <= len(SENTENCE) <= 155
    assert SENTENCE.endswith(".") and SENTENCE.count(".") == 1
    assert SENTENCE.endswith("load-bearing now.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
