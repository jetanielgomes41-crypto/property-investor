; Property Investor for Windows: one Setup file that installs (or updates) the program.
; Built on GitHub by the release workflow: ISCC /DAppVer=3.5.0 installer\setup.iss
; The program always lives in %LOCALAPPDATA%\Programs\PropertyInvestor (no administrator rights needed), the same place
; it installs itself to from the FULL zip, so both ways end in the same program and the same data.
; Running a newer Setup over an installed program updates it: the data, update and fonts folders are never touched.

#ifndef AppVer
  #define AppVer "0.0.0"
#endif

[Setup]
AppId={{870124B6-9701-4B71-BE29-B969A1A00A86}
AppName=Property Investor
AppVersion={#AppVer}
AppVerName=Property Investor V{#AppVer}
AppPublisher=EIGER VISUALS
AppCopyright=Copyright EIGER VISUALS. All rights reserved.
AppPublisherURL=https://www.eigervisuals.com
DefaultDirName={localappdata}\Programs\PropertyInvestor
DisableDirPage=yes
DisableProgramGroupPage=yes
DisableReadyPage=yes
UsePreviousAppDir=no
PrivilegesRequired=lowest
OutputDir=..\dist_setup
OutputBaseFilename=PropertyInvestor-Setup
SetupIconFile=..\icon.ico
UninstallDisplayIcon={app}\PropertyInvestor.exe
UninstallDisplayName=Property Investor
VersionInfoVersion={#AppVer}
Compression=lzma2/max
SolidCompression=yes
WizardStyle=modern
CloseApplications=yes
RestartApplications=no
ShowLanguageDialog=auto

[Languages]
Name: "pt"; MessagesFile: "compiler:Languages\Portuguese.isl"
Name: "en"; MessagesFile: "compiler:Default.isl"
Name: "fr"; MessagesFile: "compiler:Languages\French.isl"
Name: "es"; MessagesFile: "compiler:Languages\Spanish.isl"

[InstallDelete]
; the program's own libraries are replaced whole, so nothing of an older version stays behind
Type: filesandordirs; Name: "{app}\_internal"
; one shortcut of each, named with the version (an older one is replaced; one pinned to the taskbar is left alone)
Type: files; Name: "{userdesktop}\Property Investor*.lnk"
Type: files; Name: "{userprograms}\Property Investor*.lnk"

[Files]
Source: "..\dist\PropertyInvestor\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{userdesktop}\Property Investor V{#AppVer}"; Filename: "{app}\PropertyInvestor.exe"; WorkingDir: "{app}"; Comment: "Property Investor V{#AppVer} by Eiger Visuals"
Name: "{userprograms}\Property Investor V{#AppVer}"; Filename: "{app}\PropertyInvestor.exe"; WorkingDir: "{app}"; Comment: "Property Investor V{#AppVer} by Eiger Visuals"

[Run]
Filename: "{app}\PropertyInvestor.exe"; Description: "{cm:LaunchProgram,Property Investor}"; Flags: nowait postinstall skipifsilent

; Uninstalling removes the program files only: the archive (in Documents or wherever it was set) and the program's
; data folder stay, so a reinstall finds everything as it was.
