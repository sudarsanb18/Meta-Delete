import pymupdf
import os

def delete_metadata():
    folder_path = input("Enter the folder path containing PDF files: ").strip().strip('"')
    if not os.path.isdir(folder_path):
        print("Error : Folder no found.")
        return
    pdf_count = 0
    success_count = 0
    for filename in os.listdir(folder_path):
        if filename.lower().endswith(".pdf"):
            pdf_count += 1
            file_path = os.path.join(folder_path, filename)
            try:
                doc = pymupdf.open(file_path)
                doc.set_metadata({})
                output_path = os.path.join(
                    folder_path,
                    os.path.splitext(filename)[0] + "_cleaned.pdf"
                )
                doc.save(output_path, garbage = 4, deflate = True)
                doc.close()
                success_count += 1
                print(f"[SUCCESS] {filename}")
            except Exception as e:
                print(f"[FAILED] {filename} - {e}")
    print("\n========== SUMMARY ==========")
    print(f"Total PDFs found: {pdf_count}")
    print(f"Successfully cleaned: {success_count}")
    print(f"Failed: {pdf_count - success_count}")
    print("=============================")
delete_metadata()