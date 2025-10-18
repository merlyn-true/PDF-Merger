import PyPDF2
import sys
import os

# Create a merger object
merge = PyPDF2.PdfMerger()

# Loop through files in the current directory
for file in os.listdir(os.curdir):
    if file.endswith('.pdf'):
        # Append each PDF file to the merger
        merge.append(file)

# Create a filename for the merged PDF
filename = input("Choose a filename for the merged PDF (without .pdf extension): ")

# Write out the merged PDF to a new file
merge.write(f"{filename}.pdf")
merge.close()
print(f"Merged PDF saved as {filename}.pdf")
