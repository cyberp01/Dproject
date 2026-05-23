# Windows Build

This project is prepared for a PyInstaller `--onedir` Windows package.

## Build Machine Requirements

Install these on the Windows build machine:

- Python 3.12 or 3.13
- Git
- uv

End users do not need to install these. They only receive the built `dist/DProject` folder.

## Build

From PowerShell at the repository root:

```powershell
.\packaging\build_windows.ps1
```

The script syncs the project with the `build` dependency group, builds the executable, copies `config/`, and creates empty `input/` and `output/` folders.

The build output is:

```text
dist/
└── DProject/
    ├── DProject.exe
    ├── _internal/
    ├── config/
    ├── input/
    └── output/
```

## Runtime Layout

Before running `DProject.exe`, put the input CSV files here:

```text
dist/DProject/input/01_planning.csv
dist/DProject/input/02_pending_po.csv
dist/DProject/input/03_current_month_tracking_records.csv
```

The default config files are copied into:

```text
dist/DProject/config/planning_item_scope.csv
dist/DProject/config/plant_mapping.csv
dist/DProject/config/po_blacklist.csv
```

Run:

```powershell
.\dist\DProject\DProject.exe
```

The generated output is written to:

```text
dist/DProject/output/04_next_month_tracking_record.csv
```

## CLI Overrides

The executable also accepts explicit paths:

```powershell
.\dist\DProject\DProject.exe `
  --planning C:\data\01_planning.csv `
  --pending-po C:\data\02_pending_po.csv `
  --current-month-tracking C:\data\03_current_month_tracking_records.csv `
  --output C:\data\04_next_month_tracking_record.csv
```
