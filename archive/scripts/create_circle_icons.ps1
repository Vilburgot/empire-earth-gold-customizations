Add-Type -AssemblyName System.Drawing
$ErrorActionPreference='Stop'
$dest=Join-Path $PSScriptRoot 'circle-ui-assets'
[IO.Directory]::CreateDirectory($dest) | Out-Null
function Col($hex) { [Drawing.ColorTranslator]::FromHtml($hex) }
function FillShape($g,$pts,$color) {
  $p=[Drawing.PointF[]]@($pts | ForEach-Object { [Drawing.PointF]::new($_[0],$_[1]) })
  $b=[Drawing.SolidBrush]::new((Col $color));$g.FillPolygon($b,$p);$b.Dispose()
}
$states=@('initiative-on','initiative-off','initiative-mixed','range-10','range-15','range-20','range-30','range-40','range-mixed')
foreach($name in $states) {
 foreach($mode in @('normal','hover','pressed')) {
  $bmp=[Drawing.Bitmap]::new(128,128,[Drawing.Imaging.PixelFormat]::Format32bppArgb)
  $g=[Drawing.Graphics]::FromImage($bmp);$g.SmoothingMode=[Drawing.Drawing2D.SmoothingMode]::AntiAlias
  $g.TextRenderingHint=[Drawing.Text.TextRenderingHint]::AntiAliasGridFit
  $g.Clear([Drawing.Color]::Transparent)
  $outer=[Drawing.Rectangle]::new(2,2,123,123)
  $ring=[Drawing.Drawing2D.LinearGradientBrush]::new($outer,(Col '#fff4c9'),(Col '#5f4b28'),45)
  $g.FillEllipse($ring,$outer);$ring.Dispose()
  $pen=[Drawing.Pen]::new((Col '#292a24'),3);$g.DrawEllipse($pen,$outer);$pen.Dispose()
  $inner=[Drawing.Rectangle]::new(10,10,107,107)
  $top=if($mode -eq 'hover'){'#fff2ae'}elseif($mode -eq 'pressed'){'#947235'}else{'#eac66b'}
  $bottom=if($mode -eq 'pressed'){'#d1ae5c'}else{'#836126'}
  $face=[Drawing.Drawing2D.LinearGradientBrush]::new($inner,(Col $top),(Col $bottom),80)
  $g.FillEllipse($face,$inner);$face.Dispose()
  $pen=[Drawing.Pen]::new((Col '#503b1e'),2);$g.DrawEllipse($pen,$inner);$pen.Dispose()
  $pen=[Drawing.Pen]::new((Col '#ffeac0'),2);$g.DrawArc($pen,6,6,115,115,190,130);$pen.Dispose()
  if($mode -eq 'pressed') { $g.TranslateTransform(1,2) }
  if($name.StartsWith('initiative')) {
    # An engraved pickaxe and a curved arrow: work started without a new order.
    FillShape $g @(@(44,75),@(51,79),@(83,29),@(77,25)) '#33281d'
    FillShape $g @(@(47,73),@(51,75),@(80,29),@(77,28)) '#b78647'
    FillShape $g @(@(32,29),@(52,22),@(78,23),@(97,38),@(79,31),@(57,30),@(35,35)) '#302d25'
    FillShape $g @(@(35,28),@(54,24),@(78,25),@(92,34),@(77,29),@(55,28),@(35,32)) '#e3dfc6'
    $ink=if($name -eq 'initiative-off'){'#6d3827'}elseif($name -eq 'initiative-mixed'){'#60502e'}else{'#28532c'}
    $pen=[Drawing.Pen]::new((Col $ink),6);$pen.StartCap=[Drawing.Drawing2D.LineCap]::Round
    $g.DrawArc($pen,26,35,61,49,12,238);$pen.Dispose()
    FillShape $g @(@(77,72),@(91,71),@(86,58)) $ink
    $label=if($name -eq 'initiative-on'){'ON'}elseif($name -eq 'initiative-off'){'OFF'}else{'MIX'}
  } else {
    # A compass rose and a dotted search circle, readable at the native 32 px size.
    $pen=[Drawing.Pen]::new((Col '#554323'),2);$g.DrawEllipse($pen,29,22,70,65);$pen.Dispose()
    FillShape $g @(@(64,17),@(74,51),@(64,81),@(54,51)) '#3b3327'
    FillShape $g @(@(64,22),@(69,51),@(64,51)) '#f7efd1'
    FillShape $g @(@(64,51),@(69,51),@(64,75)) '#8c382d'
    FillShape $g @(@(31,51),@(64,42),@(97,51),@(64,60)) '#554b35'
    FillShape $g @(@(34,51),@(64,46),@(64,51)) '#f4e9c9'
    $b=[Drawing.SolidBrush]::new((Col '#e9d99c'));$g.FillEllipse($b,59,46,10,10);$b.Dispose()
    $label=if($name -eq 'range-mixed'){'MIX'}else{$name.Replace('range-','')+'%'}
  }
  # Label inside the medallion; nothing is drawn on the citizen's attribute panel.
  $font=[Drawing.Font]::new('Arial',23,[Drawing.FontStyle]::Bold,[Drawing.GraphicsUnit]::Pixel)
  $fmt=[Drawing.StringFormat]::new();$fmt.Alignment=[Drawing.StringAlignment]::Center
  $b=[Drawing.SolidBrush]::new((Col '#f9e8b2'));$g.DrawString($label,$font,$b,[Drawing.RectangleF]::new(13,87,104,28),$fmt);$b.Dispose()
  $b=[Drawing.SolidBrush]::new((Col '#28271f'));$g.DrawString($label,$font,$b,[Drawing.RectangleF]::new(12,86,104,28),$fmt);$b.Dispose()
  $font.Dispose();$fmt.Dispose();$g.Dispose()
  $bmp.Save((Join-Path $dest "$name-$mode.png"),[Drawing.Imaging.ImageFormat]::Png)
  $bmp.Dispose()
 }
}
Write-Output 'Created 27 original circular icon variants.'
