"""Extract the truncated portion of the user's humanized text."""
import json

TRANSCRIPT = r"C:\Users\global-pc\.gemini\antigravity\brain\ae121cd5-412c-40e6-ad98-eb29ab9f7a44\.system_generated\logs\transcript_full.jsonl"
OUTPUT = r"c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\humanized_text_full.txt"

with open(TRANSCRIPT, "r", encoding="utf-8") as f:
    for i, line in enumerate(f):
        if i + 1 == 347:
            obj = json.loads(line)
            content = obj.get("content", "")
            # Write just the content portion after the truncation marker
            idx = content.find("Despite AWGN set to 15 dB")
            if idx >= 0:
                with open(OUTPUT, "w", encoding="utf-8") as out:
                    out.write(content[idx:])
                print(f"Written from 'Despite AWGN...' onwards, length = {len(content[idx:])}")
            else:
                print("Phrase not found, writing full content")
                with open(OUTPUT, "w", encoding="utf-8") as out:
                    out.write(content)
            break
