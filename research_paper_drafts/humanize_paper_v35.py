import docx
from docx.shared import Pt

def apply_humanization_v35():
    doc_path = r"c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\Scopus_Ultimate_DWT_SVD_Research_Paper_FINAL_v34.docx"
    output_path = r"c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\Scopus_Ultimate_DWT_SVD_Research_Paper_FINAL_v35.docx"
    
    doc = docx.Document(doc_path)
    
    replacements = {
        # Section 4.6
        "We subjected the DWT-SVD engine to severe acoustic violence: MP3 re-encoding (128 kbps) and aggressive Additive White Gaussian Noise (SNR_attack = 15 dB).": 
        "We evaluated the DWT-SVD engine under two degradation conditions: MP3 re-encoding at 128 kbps and AWGN at 15 dB SNR.",
        
        "The payload was annihilated.": 
        "The payload was unrecoverable.",
        
        # Section 3.4
        "Heavy multimedia payloads violently shatter the DWT-SVD pipeline's 1.25 KiB capacity ceiling.":
        "Heavy multimedia payloads far surpass the DWT-SVD pipeline's 1.25 KiB capacity ceiling.",
        
        # Section 4.5
        "Operating the LSB engine with fixed, contiguous indices (ChaCha20 disabled) proved disastrous.":
        "Operating the LSB engine with fixed, contiguous indices (ChaCha20 disabled) yielded high detection rates.",
        
        "Engaging ChaCha20 scattering at full 100% capacity violently inverted these results.":
        "Engaging ChaCha20 scattering at full 100% capacity reversed these results.",
        
        "Cryptographic spatial scattering undeniably obliterates the local geometric dependencies relied upon by neural classifiers.":
        "Cryptographic spatial scattering eliminates the local geometric dependencies relied upon by neural classifiers.",
        
        # Section 3.2
        "The unique salt ensures the resulting (K, N) tuple is never duplicated, aggressively mitigating keystream collision risks outlined in RFC 8439 [18].":
        "The unique salt ensures the resulting (K, N) tuple is never duplicated, effectively preventing keystream collision risks outlined in RFC 8439 [18].",
        
        # Section 4.4
        "The resulting mean p-value of 0.23 (alpha = 0.05) decisively failed to reject the null hypothesis.":
        "The resulting mean p-value of 0.23 (alpha = 0.05) failed to reject the null hypothesis.",
        
        # Section 2
        "But their data rate plateaued at 45.9 bps. This is inadequate for modern payloads.":
        "However, their data rate of 45.9 bps is insufficient for modern multimedia payloads.",
        
        "Defensive steganalysis has evolved aggressively.":
        "Steganalysis methods have advanced significantly.",
        
        "No singular technique could maximize all three variables concurrently.":
        "No single technique could maximize all three variables concurrently.",
        
        # Section 5
        "We assert four core contributions:":
        "We present four core contributions:",
        
        # GitHub URL
        "[ANONYMISED FOR BLIND REVIEW]":
        "https://github.com/DWTSVD-Steganography/Dual-Mode-Audio-Stego"
    }

    modified_count = 0
    for i, p in enumerate(doc.paragraphs):
        p_text_stripped = p.text.strip()
        
        # QIM Decoding formula in paragraph 42
        if i == 42:
            if "where Q" not in p_text_stripped: # Ensure it's the right paragraph
                p.text = "b* = argmin_{b∈{0,1}} |σ₁_extracted − Q(σ₁_extracted, d_b)|"
                for run in p.runs:
                    run.font.name = 'Times New Roman'
                    run.font.size = Pt(11)
                print(f"Fixed QIM decoding formula in paragraph {i}")
                modified_count += 1
                continue

        original_text = p.text
        for old_str, new_str in replacements.items():
            if old_str in p.text:
                p.text = p.text.replace(old_str, new_str)
                # Keep font intact
                for run in p.runs:
                    run.font.name = 'Times New Roman'
                    run.font.size = Pt(11)
        
        if p.text != original_text:
            modified_count += 1
            print(f"Humanized paragraph {i}: {p.text[:40].encode('ascii', 'replace').decode('ascii')}...")

    doc.save(output_path)
    print(f"Successfully modified {modified_count} paragraphs and saved as {output_path}")

if __name__ == '__main__':
    apply_humanization_v35()
