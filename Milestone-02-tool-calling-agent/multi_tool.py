"""
Chain two tools: search → summarize.
"""
def search(topic): return f"Article: {topic} is trending"
def summarize(text): return f"Summary: {text[:30]}..."

article = search("AI agents")
summary = summarize(article)

print(article)
print(summary)