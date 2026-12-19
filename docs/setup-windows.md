# Windows Setup Guide (Beginner-Friendly)

## Verified Environment

| Tool | Installed Version | Command to Use |
| :--- | :--- | :--- |
| Python | `3.10.0` | `python` *(note: `py` launcher is not installed—use `python` instead)* |
| pip | `26.1.1` | `python -m pip` |
| Node.js | `v24.14.1` | `node` |
| npm | `11.11.0` | `npm` |
| Git | `2.51.0.windows.2` | `git` |

---

## Phase-by-Phase Commands (Run Only When Approved)

> Do **not** install anything yet—these commands are documented for when we begin Phases 2 and 5.

### Backend Virtual Environment (Phase 2)
```powershell
cd "C:\Users\JHANSI HOUDEKARI\OneDrive\Desktop\Documents\RoadGuardian-AI\backend"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks script activation, run this once for the current terminal session:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
```

### Frontend Dev Server (Phase 5)
```powershell
cd "C:\Users\JHANSI HOUDEKARI\OneDrive\Desktop\Documents\RoadGuardian-AI\frontend"
npm run dev
```

---

## Troubleshooting Tips for Windows

1. **Automated terminal says `powershell: executable file not found in %PATH%`:**
   - Open **Start** → search **Edit the system environment variables** → **Environment Variables...**
   - Under **System variables** (or **User variables**), edit **`Path`** and confirm `C:\Windows\System32\WindowsPowerShell\v1.0\` is listed.
   - Save and restart your IDE.
2. **Slow installs inside OneDrive:**
   - Your project lives inside `OneDrive\Desktop\Documents\RoadGuardian-AI`. If `.venv` creation or `npm install` ever feels slow or reports file-lock warnings, temporarily pause OneDrive syncing during installation.
   - `.venv`, `node_modules`, and local `.db` files are already excluded in `.gitignore`.
