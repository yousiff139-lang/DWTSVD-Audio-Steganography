"""Get the FULL untruncated user content from transcript line 347."""
import json

TRANSCRIPT = r"C:\Users\global-pc\.gemini\antigravity\brain\ae121cd5-412c-40e6-ad98-eb29ab9f7a44\.system_generated\logs\transcript_full.jsonl"
OUTPUT = r"c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\humanized_full_raw.txt"

with open(TRANSCRIPT, "r", encoding="utf-8") as f:
    for i, line in enumerate(f):
        if i + 1 == 347:
            obj = json.loads(line)
            content = obj.get("content", "")
            with open(OUTPUT, "w", encoding="utf-8") as out:
                out.write(content)
            print(f"Total content length: {len(content)} chars")
            # Show last 500 chars
            print(f"\n--- LAST 500 CHARS ---")
            print(content[-500:])
            break
