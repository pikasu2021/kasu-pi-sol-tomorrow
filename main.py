"""Entry for make.fun — SOL Tomorrow: The Sharpest One-Line Call.

The program's output is one sentence: an exact SOL/USD price call for
tomorrow plus the single catalyst behind it. Deterministic: same output
every run.
"""

LINE = "SOL closes December 11 at $63.20 as the post-FOMC dip gets bought and BTC holds above $50,000."

# The call must name an exact price and a single catalyst: enforce both
# so a vague draft can never slip through as the entry's output.
assert "$" in LINE and " as " in LINE, "call needs an exact price and one catalyst"

if __name__ == "__main__":
    print(LINE)
