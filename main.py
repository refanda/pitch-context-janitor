import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "exchange.txt")
DST = "/output/entry.txt"


def main():
    with open(SRC, encoding="utf-8") as f:
        text = f.read()
    assert 1 <= len(text) <= 1000, len(text)
    assert text.strip(), "exchange text must not be only whitespace"
    assert "Context Janitor" in text, "pitch subject missing"
    assert "84 out of 100" in text, "funded investor verdict missing"
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SRC, DST)
    with open(DST, encoding="utf-8") as f:
        assert f.read() == text, "copied exchange text differs from source"


if __name__ == "__main__":
    main()
