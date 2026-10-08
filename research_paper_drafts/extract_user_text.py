"""Extract the user's humanized text from the conversation transcript."""
import json, os

TRANSCRIPT = r"C:\Users\global-pc\.gemini\antigravity\brain\ae121cd5-412c-40e6-ad98-eb29ab9f7a44\.system_generated\logs\transcript_full.jsonl"
OUTPUT = r"c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\humanized_text.txt"

# Find the USER_INPUT that contains the humanized text (the one with "A fresh approach")
with open(TRANSCRIPT, "r", encoding="utf-8") as f:
    for i, line in enumerate(f):
        try:
            obj = json.loads(line)
        except:
            continue
        if obj.get("type") == "USER_INPUT" and "A fresh approach to hiding sound" in obj.get("content", ""):
            print(f"Found at line {i+1}, length = {len(obj['content'])}")
            with open(OUTPUT, "w", encoding="utf-8") as out:
                out.write(obj["content"])
            print(f"Written to {OUTPUT}")
            break
    else:
        # Try all USER_INPUT entries
        print("Not found by phrase. Listing all USER_INPUT entries...")
        f.seek(0)
        for i, line in enumerate(f):
            try:
                obj = json.loads(line)
            except:
                continue
            if obj.get("type") == "USER_INPUT":
                content = obj.get("content", "")
                print(f"  Line {i+1}: len={len(content)}, start={content[:80]!r}")
