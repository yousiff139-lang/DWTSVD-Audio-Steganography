import os
import zipfile

def create_zip():
    base_dir = r"c:\Users\global-pc\Downloads\DWTSVD.Proj"
    zip_path = os.path.join(base_dir, "Supplementary_Materials_Code_and_Figures.zip")
    
    # Files to include
    files_to_zip = {
        # Source Code
        "backend/stego_core.py": "Source_Code/stego_core.py",
        "backend/main.py": "Source_Code/main.py",
        "backend/requirements.txt": "Source_Code/requirements.txt",
        
        # High Resolution Figures
        "research_paper_drafts/fig1_transmitter.png": "High_Resolution_Figures/fig1_transmitter_architecture.png",
        "research_paper_drafts/fig2_receiver.png": "High_Resolution_Figures/fig2_receiver_architecture.png",
        "research_paper_drafts/fig3_routing_flowchart.png": "High_Resolution_Figures/fig3_routing_flowchart.png",
        "research_paper_drafts/fig4_snr_distribution.png": "High_Resolution_Figures/fig4_snr_distribution.png",
        "research_paper_drafts/fig5_cnn_ablation.png": "High_Resolution_Figures/fig5_cnn_ablation.png",
        "research_paper_drafts/fig6_snr_comparison.png": "High_Resolution_Figures/fig6_snr_comparison.png",
        "research_paper_drafts/fig7_spectrogram_comparison.png": "High_Resolution_Figures/fig7_spectrogram_comparison.png"
    }
    
    # Create a README for the supplementary materials
    readme_content = """# Supplementary Materials

This archive contains the supplementary materials for the manuscript:
"A Dual-Mode Audio Steganography Framework Combining DWT-SVD and Adaptive LSB with Cryptographic Permutation"

## Contents:

1. **Source_Code/** 
   Contains the Python implementation of the proposed Dual-Mode Framework.
   - `stego_core.py`: The core algorithmic implementation containing the DWT-SVD and LSB embedding/extraction routines, Psychoacoustic Model (PAM) calculations, and ChaCha20 cryptographic permutation.
   - `main.py`: The API interface showing how the core algorithm is invoked.
   - `requirements.txt`: Python library dependencies required to run the code.

2. **High_Resolution_Figures/**
   Contains high-resolution lossless (PNG) versions of all the figures used in the manuscript, provided for clear zooming and detailed inspection by the reviewers and editors.

## Reproducibility
We provide this source code to guarantee the reproducibility of our reported Signal-to-Noise Ratio (SNR), Objective Difference Grade (ODG), and robustness metrics under MP3/AWGN channel attacks. Reviewers are encouraged to inspect the mathematical formulation within `stego_core.py` which aligns perfectly with the manuscript's descriptions.
"""
    readme_path = os.path.join(base_dir, "Supplementary_README.md")
    with open(readme_path, "w", encoding="utf-8") as f:
        f.write(readme_content)
        
    files_to_zip["Supplementary_README.md"] = "README.md"
    
    with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for local_path, arcname in files_to_zip.items():
            full_path = os.path.join(base_dir, local_path)
            if os.path.exists(full_path):
                zipf.write(full_path, arcname=arcname)
                print(f"Added {local_path} -> {arcname}")
            else:
                print(f"Warning: {full_path} not found.")
                
    print(f"\nSuccessfully created {zip_path}")

if __name__ == "__main__":
    create_zip()
