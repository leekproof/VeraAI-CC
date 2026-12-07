import os
os.environ["CUDA_VISIBLE_DEVICES"] = "0"
import ollama
import sys
from scraper import scrape_url
from exporter import export
from rag import build_collection, retrieve

topic = sys.argv[1]
file_type = sys.argv[2]
sources = sys.argv[3:]

raw_sources = {}
for source in sources:
    if source.endswith(".pdf") and os.path.exists(source):
        print(f"reading pdf {source}...")
        from pdf_reader import read_pdf
        raw_sources[source] = read_pdf(source)
    else:
        print(f"scraping {source}...")
        raw_sources[source] = scrape_url(source)

if raw_sources:
    print("building knowledge base...")
    collection = build_collection(raw_sources)
    source_text = retrieve(collection, topic)
    print("generating document...")
else:
    source_text = ""

if source_text:
    prompt = f"""Using the following source material, write a detailed {file_type} document about: {topic}

SOURCE MATERIAL:
{source_text}

Requirements:
- Use proper {file_type} formatting
- Cite the sources inline where relevant using [Source](url) format
- Only cite the sources provided, don't make up others
- Include a sources section at the bottom
- Use these sources as reference, write in your own words, do not copy sentences directly
- Prioritize the first source but also draw from your own knowledge
- Check some information from other sources as well, not only the one given to you. This includes your training.
"""
else:
    prompt = f"Write a detailed {file_type} document about: {topic}"

response = ollama.chat(
    model="llama3.2:3b",
    messages=[{"role": "user", "content": prompt}]
)

content = response["message"]["content"]
filename = topic.replace(" ", "_") + "." + file_type
export(content, filename, file_type)