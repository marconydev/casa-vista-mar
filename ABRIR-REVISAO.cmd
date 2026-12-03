@echo off
setlocal
cd /d "%~dp0"
if not exist "public\fonts\Switzer-Variable.woff2" (
  echo Procurando o ZIP original Switzer_Complete nos Downloads e na pasta do projeto...
  powershell -NoProfile -Command "$roots=@((Get-Location).Path,(Split-Path (Get-Location).Path),[IO.Path]::Combine($env:USERPROFILE,'Downloads'),[IO.Path]::Combine($env:USERPROFILE,'Desktop')); $z=$null; foreach($r in $roots){if(Test-Path -LiteralPath $r){$z=Get-ChildItem -LiteralPath $r -Filter 'Switzer_Complete*.zip' -File -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending | Select-Object -First 1;if($z){break}}}; if(-not $z){Write-Host 'ZIP nao encontrado. Coloque Switzer_Complete.zip nesta pasta e execute novamente.';exit 1}; Add-Type -AssemblyName System.IO.Compression.FileSystem; $a=[IO.Compression.ZipFile]::OpenRead($z.FullName);try{$e=$a.Entries | Where-Object {$_.FullName -like '*/Fonts/WEB/fonts/Switzer-Variable.woff2'} | Select-Object -First 1;if(-not $e){throw 'Arquivo oficial WOFF2 ausente no ZIP'};$d=Join-Path (Get-Location) 'public\fonts';[IO.Directory]::CreateDirectory($d)|Out-Null;[IO.Compression.ZipFileExtensions]::ExtractToFile($e,(Join-Path $d 'Switzer-Variable.woff2'),$true)}finally{$a.Dispose()}"
  if errorlevel 1 (pause & exit /b 1)
)
where node >nul 2>nul
if not errorlevel 1 node scripts\baixar-jacuma.mjs
start "" "%~dp0REVISAO-EXPERIENCIA.html"
