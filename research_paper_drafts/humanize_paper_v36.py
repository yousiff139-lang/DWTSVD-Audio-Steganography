import docx
from docx.shared import Pt

def apply_humanization_v36():
    doc_path = r"c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\Scopus_Ultimate_DWT_SVD_Research_Paper_FINAL_v35.docx"
    output_path = r"c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\Scopus_Ultimate_DWT_SVD_Research_Paper_FINAL_v36.docx"
    
    doc = docx.Document(doc_path)
    
    replacements = {
        # 1. "continuous" -> "contiguous"
        "The algorithm segments these coefficients into continuous 16-element arrays": 
        "The algorithm segments these coefficients into contiguous 16-element arrays",
        
        # 2. Terminology: "carrier matrices", "wavelet matrices"
        "Wavelet coefficients emerged as particularly robust carrier matrices.":
        "Wavelet coefficients emerged as particularly robust embedding hosts.",
        "They demonstrated that wavelet matrices hold structural coherence significantly better":
        "They demonstrated that wavelet-based models maintain structural coherence significantly better",
        
        # 3. "intercepts" -> "receives"
        "The architecture intercepts the user's passphrase":
        "The architecture receives the user's passphrase",
        
        # 4. "instantiated" -> "generated"
        "a 96-bit cryptographic nonce (N) is instantiated for the active session":
        "a 96-bit cryptographic nonce (N) is generated for the active session",
        
        # 6. "geographic scattering" -> "coordinate permutation"
        "dictate this geographic scattering":
        "dictate this coordinate permutation",
        
        # 7. "aggressively filter" -> "effectively attenuate"
        "aggressively filter the high-frequency LSB truncation noise":
        "effectively attenuate the high-frequency LSB truncation noise",
        
        # 8. "emerge practically unscathed" -> "remain largely unperturbed"
        "emerge practically unscathed":
        "remain largely unperturbed",
        
        # 9. "provides immense clearance" -> "provides a safety margin of 1.67x"
        "provides immense clearance over the absolute maximum observed E_max (0.012).":
        "provides a safety margin of 1.67x over the absolute maximum observed E_max (0.012).",
        
        # 10. "blanketing 84.4%" -> "accounting for 84.4%"
        "blanketing 84.4% of the samples.":
        "accounting for 84.4% of the samples.",
        
        # 11. "aggressively XOR-masked" -> "XOR-masked"
        "aggressively XOR-masked":
        "XOR-masked",
        
        # 12. "this SNR spikes to 71.6 dB" -> "this SNR reaches 71.6 dB"
        "this SNR spikes to 71.6 dB":
        "this SNR reaches 71.6 dB",
        
        # 13. "disintegrated under similar duress" -> "failed under comparable conditions"
        "the adaptive spatial layer disintegrated under similar duress.":
        "the LSB mode failed under comparable conditions.",
        
        # 14. "heavy armor of the DWT-SVD framework" -> "robustness of the DWT-SVD pipeline"
        "heavy armor of the DWT-SVD framework.":
        "robustness of the DWT-SVD pipeline."
    }

    modified_count = 0
    for i, p in enumerate(doc.paragraphs):
        original_text = p.text
        for old_str, new_str in replacements.items():
            if old_str in p.text:
                p.text = p.text.replace(old_str, new_str)
                # Ensure font is kept Times New Roman, size 11
                for run in p.runs:
                    run.font.name = 'Times New Roman'
                    run.font.size = Pt(11)
        
        if p.text != original_text:
            modified_count += 1
            print(f"Humanized paragraph {i}: {p.text[:40].encode('ascii', 'replace').decode('ascii')}...")

    doc.save(output_path)
    print(f"Successfully modified {modified_count} paragraphs and saved as {output_path}")

if __name__ == '__main__':
    apply_humanization_v36()
