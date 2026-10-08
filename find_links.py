import re

with open(r'C:\Users\global-pc\.gemini\antigravity\brain\ae121cd5-412c-40e6-ad98-eb29ab9f7a44\.system_generated\steps\1491\content.md', 'r', encoding='utf-8') as f:
    text = f.read()

links = re.findall(r'href=[\'\"]?([^\'\" >]+)', text)
for link in links:
    if '.pdf' in link.lower() or '.doc' in link.lower() or '.zip' in link.lower():
        print(link)
