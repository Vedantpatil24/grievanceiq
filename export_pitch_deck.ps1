
$ppt = New-Object -ComObject PowerPoint.Application
$pptPath = (Resolve-Path 'GrievanceIQ_Startup_Buildathon_PitchDeck.pptx').Path
$pdfPath = Join-Path (Get-Location) 'GrievanceIQ_Startup_Buildathon_PitchDeck.pdf'
$pres = $ppt.Presentations.Open($pptPath, [Microsoft.Office.Core.MsoTriState]::msoTrue, [Microsoft.Office.Core.MsoTriState]::msoFalse, [Microsoft.Office.Core.MsoTriState]::msoFalse)
$pres.SaveAs($pdfPath, 32)
$pres.Close()
$ppt.Quit()
Write-Host 'PITCH DECK PDF EXPORT SUCCESS'
