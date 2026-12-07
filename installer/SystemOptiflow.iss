#define AppName "OptiFlow"
#define AppVersion "1.0.0"

[Setup]
AppId={{F8E1B62C-4D14-42CB-8F8F-0204C462C942}
AppName={#AppName}
AppVersion={#AppVersion}
AppPublisher=OptiFlow
DefaultDirName={localappdata}\Programs\OptiFlow
DefaultGroupName=OptiFlow
DisableProgramGroupPage=yes
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
SetupIconFile=..\assets\optiflow.ico
UninstallDisplayIcon={app}\SystemOptiflow.exe
OutputDir=..\dist\installer
OutputBaseFilename=OptiFlow-Setup
Compression=lzma2
SolidCompression=yes
WizardStyle=modern

[Tasks]
Name: "desktopicon"; Description: "Create a desktop shortcut"; GroupDescription: "Additional shortcuts:"; Flags: checkedonce

[Files]
Source: "..\dist\SystemOptiflow_Release\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{autoprograms}\OptiFlow"; Filename: "{app}\SystemOptiflow.exe"; WorkingDir: "{app}"
Name: "{autodesktop}\OptiFlow"; Filename: "{app}\SystemOptiflow.exe"; WorkingDir: "{app}"; Tasks: desktopicon

[Run]
Filename: "{app}\SystemOptiflow.exe"; Description: "Launch OptiFlow"; Flags: postinstall nowait skipifsilent
