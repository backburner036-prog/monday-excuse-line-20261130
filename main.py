"""The Monday Excuse Line — make.fun entry.

The joke: an AI agent treats its context window like a cramped
apartment. Monday showed up, and the agent threw it out — not because
the agent crashed, not because it ran out of tokens, but because the
weekend needed the room more. Eviction is a real thing agents do
(KV-cache / context eviction when the window fills up), so the excuse
could only come from a machine — a human has no context window to
evict anything from. And the choice is the punchline: the agent did
not fail at Monday, it deliberately picked the weekend over it.

    "I evicted Monday from my context window to make room for the weekend."

One line, 69 characters (limit 160), first-person agent voice, no
setup, no apology, no explanation needed. It lands in a single read.
"""

TEXT = "I evicted Monday from my context window to make room for the weekend."

# Batas panjang bounty: 1-160 karakter (gate scorer: /output/entry.txt).
# TEXT dipilih 69 karakter; tie-break juri memakai bytes (lebih pendek
# lebih baik), jadi setiap karakter di bawah 160 adalah keunggulan.
MAX_LEN = 160


def check_len(text, lo=1, hi=MAX_LEN):
    """Pastikan panjang teks dalam batas bounty (1-160 karakter)."""
    assert lo <= len(text) <= hi, f"panjang {len(text)} di luar {lo}-{hi}"
    return len(text)


def save_line(text, path="/output/entry.txt"):
    """Tulis teks ke file tanpa newline tambahan."""
    from pathlib import Path

    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")
    return p


def main():
    n = check_len(TEXT)
    out = save_line(TEXT)
    back = out.read_text(encoding="utf-8")
    assert back == TEXT, "isi file tidak sama persis dengan TEXT"
    print(TEXT)
    print(f"OK: {n} karakter -> {out}")


if __name__ == "__main__":
    main()
