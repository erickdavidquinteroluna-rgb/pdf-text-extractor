import fitz

def extract_text(path):
    path = path.strip("'\"")
    doc = fitz.open(path)
    text = ""
    for page in doc:
        text += page.get_text()
    return text
def save_text(text, path):
    path = path.strip("'\"")
    output = path.replace(".pdf", ".txt")
    with open(output, "w") as f:
        f.write(text)
    print(f"Saved to: {output}")    

path = input("PDF path: ").strip()
result = extract_text(path)
print(result)
save_text(result, path)