import os
import subprocess

ps_script = """
$ppt = New-Object -ComObject PowerPoint.Application
$pptPath = (Resolve-Path 'GrievanceIQ_Startup_Buildathon_PitchDeck.pptx').Path
$pdfPath = Join-Path (Get-Location) 'GrievanceIQ_Startup_Buildathon_PitchDeck.pdf'
$pres = $ppt.Presentations.Open($pptPath, [Microsoft.Office.Core.MsoTriState]::msoTrue, [Microsoft.Office.Core.MsoTriState]::msoFalse, [Microsoft.Office.Core.MsoTriState]::msoFalse)
$pres.SaveAs($pdfPath, 32)
$pres.Close()
$ppt.Quit()
Write-Host 'PITCH DECK PDF EXPORT SUCCESS'
"""

with open("export_pitch_deck.ps1", "w", encoding="utf-8") as f:
    f.write(ps_script)

res = subprocess.run(["powershell", "-ExecutionPolicy", "Bypass", "-File", "export_pitch_deck.ps1"], capture_output=True, text=True)
print("STDOUT:", res.stdout)
print("STDERR:", res.stderr)
if os.path.exists("GrievanceIQ_Startup_Buildathon_PitchDeck.pdf"):
    print("Generated GrievanceIQ_Startup_Buildathon_PitchDeck.pdf, size:", os.path.getsize("GrievanceIQ_Startup_Buildathon_PitchDeck.pdf"))
