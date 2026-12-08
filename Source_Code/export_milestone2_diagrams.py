"""Export the three Milestone 2 diagrams as high-resolution PNG files.

Install dependency: python -m pip install pymupdf
Run: python export_milestone2_diagrams.py Assignment2_Milestone2.pdf

The source PDF contains vector artwork. This script renders/crops the original
diagram areas; it does not claim to recreate the original authoring source.
"""
import fitz
import os
import sys

source = sys.argv[1] if len(sys.argv) > 1 else "Assignment2_Milestone2.pdf"
out_dir = "Diagrams_PNG"
os.makedirs(out_dir, exist_ok=True)
pdf = fitz.open(source)
items = [
    (2, fitz.Rect(45, 185, 565, 585), "M2_Figure_01_Context_Diagram.png"),
    (3, fitz.Rect(55, 245, 555, 785), "M2_Figure_02_Activity_Diagram.png"),
    (4, fitz.Rect(75, 315, 535, 755), "M2_Figure_03_Use_Case_Diagram.png"),
]
for page_index, area, filename in items:
    image = pdf[page_index].get_pixmap(matrix=fitz.Matrix(3, 3), clip=area, alpha=False)
    image.save(os.path.join(out_dir, filename))
    print("Created:", os.path.join(out_dir, filename))
