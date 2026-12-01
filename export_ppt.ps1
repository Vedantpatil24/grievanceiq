
$ppt = New-Object -ComObject PowerPoint.Application
$pptPath = (Resolve-Path 'template.pptx').Path
$pdfPath = Join-Path (Get-Location) 'test_out.pdf'
$pres = $ppt.Presentations.Open($pptPath, [Microsoft.Office.Core.MsoTriState]::msoTrue, [Microsoft.Office.Core.MsoTriState]::msoFalse, [Microsoft.Office.Core.MsoTriState]::msoFalse)
$pres.SaveAs($pdfPath, 32)
$pres.Close()
$ppt.Quit()
Write-Host 'PDF EXPORT SUCCESS'
