import docx
from docx.shared import Inches

def insert_images():
    doc_path = 'Scopus_Ultimate_DWT_SVD_Research_Paper_FINAL_v29.docx'
    output_path = 'Scopus_Ultimate_DWT_SVD_Research_Paper_FINAL_v30.docx'
    
    try:
        doc = docx.Document(doc_path)
    except Exception as e:
        print(f"Error opening document: {e}")
        return

    # Find Figure 1 and Figure 2 paragraphs
    fig1_idx = -1
    fig2_idx = -1
    
    for i, p in enumerate(doc.paragraphs):
        if p.text.startswith("Figure 1:"):
            fig1_idx = i
        elif p.text.startswith("Figure 2:"):
            fig2_idx = i
            
    if fig1_idx != -1:
        # Insert transmitter right before Figure 1 caption
        p1 = doc.paragraphs[fig1_idx].insert_paragraph_before()
        p1.alignment = 1 # Center alignment
        r1 = p1.add_run()
        try:
            r1.add_picture('transmitter_v29.png', width=Inches(6.0))
            print("Successfully inserted transmitter_v29.png")
        except Exception as e:
            print(f"Failed to add transmitter image: {e}")
            
    if fig2_idx != -1:
        # Since we might have shifted indices by inserting a paragraph, 
        # let's recalculate or just find it dynamically.
        # Actually, doc.paragraphs is a snapshot at the time it was called,
        # but insert_paragraph_before modifies the underlying XML.
        # It's safer to just iterate again.
        pass

    # Safer to do a fresh search
    doc.save(output_path) # Just to flush changes
    doc = docx.Document(output_path)
    
    for i, p in enumerate(doc.paragraphs):
        if p.text.startswith("Figure 2:"):
            # Check if previous paragraph has an image to avoid double insert
            # Not strictly necessary since we just loaded it
            p2 = p.insert_paragraph_before()
            p2.alignment = 1 # Center alignment
            r2 = p2.add_run()
            try:
                r2.add_picture('receiver_v29.png', width=Inches(6.0))
                print("Successfully inserted receiver_v29.png")
            except Exception as e:
                print(f"Failed to add receiver image: {e}")
            break
            
    doc.save(output_path)
    print(f"Successfully generated {output_path}")

if __name__ == '__main__':
    insert_images()
