using namespace System.Windows.Media
using namespace System.Windows.Media.Imaging
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName PresentationCore
[xml]$logo = Get-Content -LiteralPath "$PSScriptRoot/logo.svg" -Raw
$folder = [IO.Directory]::CreateDirectory("$PSScriptRoot/dist")
$brush = [BrushConverter]::new()
foreach ($size in 16,24,32,48,64,128,256) {
    $visual = [DrawingVisual]::new()
    $ctx = $visual.RenderOpen()
    $ctx.PushTransform([ScaleTransform]::new($size/96,$size/96))
    $ctx.DrawRoundedRectangle($brush.ConvertFromString($logo.svg.rect.fill),$null,[Windows.Rect]::new(0,0,96,96),24,24)
    foreach ($part in $logo.svg.path) {
        $ctx.DrawGeometry($brush.ConvertFromString($part.fill),$null,[Geometry]::Parse($part.d))
    }
    $ctx.Pop()
    $ctx.Close()
    $bitmap = [RenderTargetBitmap]::new($size,$size,96,96,[PixelFormats]::Pbgra32)
    $bitmap.Render($visual)
    $encoder = [PngBitmapEncoder]::new()
    $encoder.Frames.Add([BitmapFrame]::Create($bitmap))
    $stream = [IO.File]::Create("$folder/icon-$size.png")
    try { $encoder.Save($stream) } finally { $stream.Dispose() }
}
