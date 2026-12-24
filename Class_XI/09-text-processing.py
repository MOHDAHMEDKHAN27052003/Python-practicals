from collections import Counter
import re

text = "AI can help people. AI can analyse data."
words = re.findall(r"[a-z]+", text.lower())
counts = Counter(words)

print("Tokens:", words)
print("Word frequency:", counts)