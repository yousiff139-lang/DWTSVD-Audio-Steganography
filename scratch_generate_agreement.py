import urllib.request
from bs4 import BeautifulSoup

url = "https://www.jucs.org/ujs/jucs/info/submissions/publishing_agreement.html"
try:
    html = urllib.request.urlopen(url).read().decode('utf-8')
    soup = BeautifulSoup(html, 'html.parser')
    
    # Extract the main content (typically in a table or body)
    body_text = soup.get_text()
    
    # Save the text for inspection
    with open("jucs_agreement_extracted.txt", "w", encoding="utf-8") as f:
        f.write(body_text)
        
    print("Extracted text successfully!")
    
    # Print the lines containing fields or agreement statements
    lines = body_text.split("\n")
    for i, line in enumerate(lines):
        line_s = line.strip()
        if line_s:
            print(f"{i}: {line_s}")
            
except Exception as e:
    print(f"Error: {e}")
