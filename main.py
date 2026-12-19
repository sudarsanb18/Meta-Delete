import pymupdf
import os
def delete_metadata():
    file_path = input("Enter the path of the PDF file : ").strip().strip('"')
    if not os.path.isfile(file_path):
        print("Error : File not found")
        return
    if not file_path.lower().endswith('.pdf'):
        print("Error : Not a PDF file")
        return
    try:
        doc = pymupdf.open(file_path)
        doc.set_metadata({})
        output_path = os.path.splitext(file_path)[0] + "cleaned.pdf"
        doc.save(output_path, garbage = 4, deflate = True)
        doc.close()
        print(f"Metadata removed successfully. Cleaned file saved as: {output_path}")
    except Exception as e:
        print("Error : ",e)
delete_metadata()