from bs4 import BeautifulSoup
import re

file_path = r'C:\Users\global-pc\.gemini\antigravity\brain\ae121cd5-412c-40e6-ad98-eb29ab9f7a44\.system_generated\steps\509\content.md'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

soup = BeautifulSoup(content, 'html.parser')

text = soup.get_text(separator='\n')
# Find section starting with 'J.UCS Style Guide' or 'Author Guidelines'
match = re.search(r'(Author Guidelines.*?)(?=Review Guidelines|History of J.UCS|$)', text, re.DOTALL | re.IGNORECASE)

if match:
    # Print the first 5000 chars of the guidelines
    print(match.group(1)[:5000])
else:
    print("Not found in text")
