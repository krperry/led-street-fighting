; Inno Setup script. Run build.ps1, which compiles the game first.
#ifndef AppVersion
  #define AppVersion "1.0.0"
#endif

[Setup]
AppId={{461969AE-2CB8-58F6-8E6B-FCAC50C8708F}
AppName=LED Street Fighting
AppVersion={#AppVersion}
AppVerName=LED Street Fighting {#AppVersion}
DefaultDirName={autopf}\LED Street Fighting
DefaultGroupName=LED Street Fighting
DisableProgramGroupPage=yes
; Installs for the current user, so no administrator password is needed.
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
OutputDir=dist
OutputBaseFilename=LEDStreetFightingSetup-{#AppVersion}
UninstallDisplayIcon={app}\LEDStreetFighting.exe
SetupIconFile=assets\icon.ico
Compression=lzma2
SolidCompression=yes
WizardStyle=modern

[Tasks]
Name: "desktopicon"; Description: "Put a shortcut on the &desktop"

[InstallDelete]
; Clear the old version's libraries when upgrading.
Type: filesandordirs; Name: "{app}\_internal"

[Files]
Source: "dist\LEDStreetFighting\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion

[Icons]
Name: "{autoprograms}\LED Street Fighting"; Filename: "{app}\LEDStreetFighting.exe"
Name: "{autodesktop}\LED Street Fighting"; Filename: "{app}\LEDStreetFighting.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\LEDStreetFighting.exe"; Description: "&Play LED Street Fighting now"; Flags: nowait postinstall skipifsilent
