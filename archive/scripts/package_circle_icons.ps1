Add-Type -AssemblyName System.Drawing
$dest=Join-Path $PSScriptRoot 'circle-ui-assets'
$files=Get-ChildItem -LiteralPath $dest -Filter '*-normal.png'
$sheet=[Drawing.Bitmap]::new(384,384);$g=[Drawing.Graphics]::FromImage($sheet);$g.Clear([Drawing.Color]::FromArgb(60,61,50));$i=0
foreach($f in $files) {
 $img=[Drawing.Bitmap]::new($f.FullName);$g.DrawImage($img,([int]($i%3)*128),([int][Math]::Floor($i/3)*128),128,128);$img.Dispose();$i++
}
$g.Dispose();$sheet.Save((Join-Path $dest 'preview.png'));$sheet.Dispose()
Get-ChildItem -LiteralPath $dest -Filter '*.png' | Where-Object {$_.Name -ne 'preview.png'} | ForEach-Object {
 $bmp=[Drawing.Bitmap]::new($_.FullName)
 $rect=[Drawing.Rectangle]::new(0,0,128,128);$bits=$bmp.LockBits($rect,[Drawing.Imaging.ImageLockMode]::ReadOnly,[Drawing.Imaging.PixelFormat]::Format32bppArgb)
 $pixels=[byte[]]::new(128*128*4);[Runtime.InteropServices.Marshal]::Copy($bits.Scan0,$pixels,0,$pixels.Length);$bmp.UnlockBits($bits);$bmp.Dispose()
 $stream=[IO.MemoryStream]::new();$bw=[IO.BinaryWriter]::new($stream)
 $bw.Write([byte]0);$bw.Write([byte]1);$bw.Write([uint32]1);$bw.Write([uint32]128);$bw.Write([uint32]128);$bw.Write([byte]0)
 $bw.Write([byte[]]@(0,0,2,0,0,0,0,0,0,0,0,0,128,0,128,0,32,40));$bw.Write($pixels)
 [IO.File]::WriteAllBytes((Join-Path $dest ($_.BaseName+'.sst')),$stream.ToArray());$bw.Dispose();$stream.Dispose()
}
