import re
import os

steps_dir = r'C:\Users\global-pc\.gemini\antigravity\brain\ae121cd5-412c-40e6-ad98-eb29ab9f7a44\.system_generated\steps'

for root, dirs, files in os.walk(steps_dir):
    for f in files:
        if f == "content.md":
            path = os.path.join(root, f)
            try:
                with open(path, 'r', encoding='utf-8') as file_obj:
                    text = file_obj.read()
                # Count occurrences in body
                # If there are links with pdf or docx, let's search
                if "publishing agreement" in text.lower():
                    print(f"\nFound 'publishing agreement' in: {path}")
                    # Find all links
                    urls = re.findall(r'href=["\']([^"\']+)["\']', text)
                    for u in urls:
                        if "agreement" in u.lower() or "copyright" in u.lower():
                            if u.endswith(".pdf") or u.endswith(".docx") or u.endswith(".doc") or "download" in u.lower():
                                print("  -> Download URL:", u)
            except Exception as e:
                print(f"Error reading {path}: {e}")
