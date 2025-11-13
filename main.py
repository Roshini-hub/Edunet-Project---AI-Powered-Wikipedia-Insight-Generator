import os
import wikipedia
from transformers import pipeline

def save_to_file(topic, content, key_points):
    safe_topic = "".join(c for c in topic if c.isalnum() or c in (' ', '_', '-')).rstrip()
    filename = f"{safe_topic}.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"Topic: {topic}\n\n")
        f.write("Content:\n")
        f.write(content + "\n\n")
        f.write("Key Points:\n")
        for idx, point in enumerate(key_points, 1):
            f.write(f"{idx}. {point}\n")
    print(f"Information saved to '{filename}'")

def main():
    print("Enter a topic to search on Wikipedia (type 'exit' to quit):")
    summarizer = pipeline("summarization", model="facebook/bart-large-cnn")

    while True:
        query = input("\n> ")
        if query.lower() in {'exit', 'quit'}:
            print("Goodbye!")
            break

        try:
            print(f"Searching Wikipedia for '{query}'...")
            # Get Wikipedia page
            page = wikipedia.page(query)
            topic = page.title
            content = page.content

            print("Generating key points summary...")
            # HuggingFace summarizer may have input size limits, so we truncate content
            max_chunk = 1000
            content_for_summary = content[:max_chunk]

            summary = summarizer(content_for_summary, max_length=130, min_length=30, do_sample=False)
            summary_text = summary[0]['summary_text']

            # Split summary into points (split on '. ') for basic key points extraction
            key_points = [s.strip() + '.' for s in summary_text.split('. ') if s]

            save_to_file(topic, content, key_points)

        except wikipedia.DisambiguationError as e:
            print("Topic is ambiguous. Options include:")
            for option in e.options[:5]:
                print(" -", option)
            print("Please be more specific.")
        except wikipedia.PageError:
            print("No Wikipedia page found for that topic. Try another.")
        except Exception as e:
            print("An error occurred:", str(e))

if __name__ == "__main__":
    main()

