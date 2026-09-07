#!/usr/bin/env python
"""
08_convert_to_pdf.py - Publication-Quality PDF Conversion Engine
Automates Microsoft Word via COM to convert the monolithic master preparation guide
from DOCX to PDF, guaranteeing professional vector typography and diagram fidelity.
"""

import os
import sys
import subprocess
import shutil

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
is_final = "--final" in sys.argv
base_name = "GATE_EC_2027_COMPLETE_PREPARATION_GUIDE" if is_final else "GATE_EC_2027_PREPARATION_GUIDE_TEST"
DOCX_PATH = os.path.join(PROJECT_ROOT, f"{base_name}.docx")
PDF_PATH = os.path.join(PROJECT_ROOT, f"{base_name}.pdf")
PDF_STAGE = os.path.join(PROJECT_ROOT, "11_BOOK_GENERATION", "output", f"{base_name}.pdf")

def convert_to_pdf():
    print("=" * 70)
    print("STEP 8: COMPILING DEFINITIVE GATE EC 2027 PUBLICATION PDF")
    print("=" * 70)

    if not os.path.exists(DOCX_PATH):
        raise FileNotFoundError(f"Missing master DOCX: {DOCX_PATH}")

    docx_size = os.path.getsize(DOCX_PATH)
    print(f"Source Document: {DOCX_PATH} ({docx_size:,} bytes)")
    print(f"Destination PDF: {PDF_PATH}")

    # PowerShell Word COM conversion script
    ps_cmd = f"""
    $ErrorActionPreference = 'Stop'
    $docx = '{DOCX_PATH.replace("'", "''")}'
    $pdf  = '{PDF_PATH.replace("'", "''")}'

    Write-Host "Launching Microsoft Word COM engine..."
    $word = New-Object -ComObject Word.Application
    $word.Visible = $False
    $word.DisplayAlerts = [Microsoft.Office.Interop.Word.WdAlertLevel]::wdAlertsNone

    try {{
        Write-Host "Opening document: $docx"
        $doc = $word.Documents.Open($docx, $False, $True) # ReadOnly

        Write-Host "Exporting to PDF: $pdf"
        # 17 = wdFormatPDF
        $doc.SaveAs([ref]$pdf, [ref]17)
        $doc.Close([ref]0) # wdDoNotSaveChanges
        Write-Host "Word conversion finished successfully."
    }}
    finally {{
        $word.Quit()
        [System.Runtime.Interopservices.Marshal]::ReleaseComObject($word) | Out-Null
        [System.GC]::Collect()
        [System.GC]::WaitForPendingFinalizers()
    }}
    """

    print("Executing Word COM automation via PowerShell...")
    res = subprocess.run(["powershell", "-NoProfile", "-Command", ps_cmd], capture_output=True, text=True)

    print("PowerShell Output:")
    print(res.stdout)
    if res.stderr:
        print("PowerShell Stderr / Warnings:")
        print(res.stderr)

    if not os.path.exists(PDF_PATH) or os.path.getsize(PDF_PATH) == 0:
        raise RuntimeError(f"PDF creation failed! File {PDF_PATH} does not exist or is empty.")

    # Mirror to 11_BOOK_GENERATION/output/
    os.makedirs(os.path.dirname(PDF_STAGE), exist_ok=True)
    shutil.copyfile(PDF_PATH, PDF_STAGE)
    print(f"Mirrored PDF to: {PDF_STAGE}")

    pdf_size = os.path.getsize(PDF_PATH)
    print(f"\nDefinitive Publication PDF Successfully Compiled!")
    print(f"Final File Size: {pdf_size:,} bytes")
    print("=" * 70)
    print("PDF CONVERSION COMPLETED")
    print("=" * 70)

if __name__ == "__main__":
    convert_to_pdf()
