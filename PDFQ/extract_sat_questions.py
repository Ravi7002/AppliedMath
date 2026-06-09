import fitz
import os
import base64
import html

def process_pdf(pdf_path, output_dir):
    filename = os.path.basename(pdf_path)
    output_filename = os.path.splitext(filename)[0] + ".html"
    output_path = os.path.join(output_dir, output_filename)
    
    print(f"Processing {filename}...")
    doc = fitz.open(pdf_path)
    
    html_parts = []
    html_parts.append('<!DOCTYPE html>')
    html_parts.append('<html><head><meta charset="utf-8">')
    html_parts.append('<title>' + html.escape(filename) + '</title>')
    html_parts.append('<style>')
    html_parts.append('body { font-family: sans-serif; max-width: 800px; margin: 0 auto; padding: 20px; line-height: 1.6; color: #333; }')
    html_parts.append('.page-divider { border-top: 2px dashed #ccc; margin: 40px 0; text-align: center; color: #999; }')
    html_parts.append('img { max-width: 100%; height: auto; display: inline-block; vertical-align: middle; margin: 5px 0; }')
    html_parts.append('p { margin: 10px 0; }')
    html_parts.append('</style>')
    html_parts.append('</head><body>')
    html_parts.append(f'<h1>{html.escape(filename)}</h1>')
    
    for page_num in range(len(doc)):
        page = doc[page_num]
        html_parts.append(f'<div class="page-divider">Page {page_num + 1}</div>')
        
        page_dict = page.get_text("dict")
        if "blocks" not in page_dict:
            continue
            
        for block in page_dict["blocks"]:
            if block["type"] == 0:  # Text block
                text = ""
                for line in block["lines"]:
                    for span in line["spans"]:
                        text += span["text"] + " "
                
                clean_text = html.escape(text.strip())
                if clean_text:
                    html_parts.append(f"<p>{clean_text}</p>")
            elif block["type"] == 1:  # Image block
                img_bytes = block["image"]
                img_base64 = base64.b64encode(img_bytes).decode("utf-8")
                ext = block["ext"]
                # In PyMuPDF, images are often small math formulas inline
                html_parts.append(f'<img src="data:image/{ext};base64,{img_base64}" />')
    
    html_parts.append('</body></html>')
    
    with open(output_path, "w", encoding="utf-8") as f:
        f.write("\n".join(html_parts))
    print(f"Saved {output_path}")

def main():
    pdf_dir = r"c:\Coding\AppliedMath\PDFQ\SAT"
    output_dir = os.path.join(pdf_dir, "extracted_views")
    os.makedirs(output_dir, exist_ok=True)
    
    if not os.path.exists(pdf_dir):
        print(f"Directory not found: {pdf_dir}")
        return
        
    pdf_files = [f for f in os.listdir(pdf_dir) if f.lower().endswith(".pdf")]
    if not pdf_files:
        print(f"No PDF files found in {pdf_dir}")
        return
        
    for pdf_file in pdf_files:
        pdf_path = os.path.join(pdf_dir, pdf_file)
        process_pdf(pdf_path, output_dir)
        
    print("All PDFs processed successfully.")

if __name__ == "__main__":
    main()
