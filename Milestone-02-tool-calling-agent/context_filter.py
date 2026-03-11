def preprocess(text):

    # simulate trimming context
    return text[:200]


long_article = "AI is transforming the world. " * 200

processed = preprocess(long_article)

print("Original length:", len(long_article))
print("Processed length:", len(processed))