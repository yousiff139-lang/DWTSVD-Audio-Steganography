from bs4 import BeautifulSoup
file_path = r'C:\Users\global-pc\.gemini\antigravity\brain\ae121cd5-412c-40e6-ad98-eb29ab9f7a44\.system_generated\steps\509\content.md'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

soup = BeautifulSoup(content, 'html.parser')
links = soup.find_all('a', href=True)
for link in links:
    href = link['href'].lower()
    if href.startswith('#') or href.startswith('/'): continue
    print(href)
