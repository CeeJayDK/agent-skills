@echo off
rem Copies the fonts Claude needs for rendering ASCII art to Desktop\ascii-fonts, then opens that folder.
set "DEST=%USERPROFILE%\Desktop\ascii-fonts"
if not exist "%DEST%" mkdir "%DEST%"
for %%F in (cour.ttf consola.ttf lucon.ttf) do (
  if exist "%WINDIR%\Fonts\%%F" (
    copy /Y "%WINDIR%\Fonts\%%F" "%DEST%\" >nul
  ) else if exist "%LOCALAPPDATA%\Microsoft\Windows\Fonts\%%F" (
    copy /Y "%LOCALAPPDATA%\Microsoft\Windows\Fonts\%%F" "%DEST%\" >nul
  ) else (
    echo Not found: %%F
  )
)
echo Fonts copied to %DEST% - attach them in the Claude chat.
explorer "%DEST%"
