# Contributing to AppStickManager

## Scope

AppStickManager is the Windows desktop application of ASM Platform. Analysis logic should live in `asm-core` whenever possible. UI integration and desktop-specific behavior belong here.

## Ground rules

- Keep the original disk image read-only at all times.
- Do not add direct write support to images unless the change is explicitly planned and reviewed.
- Prefer moving reusable logic into `asm-core` instead of duplicating it in the GUI project.
- Keep Windows behavior explicit and documented.

## Setup

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Before opening a pull request

- Run the app locally with `python src/app.py`.
- Run `python -m compileall src tests`.
- Run `python -m unittest discover -s tests -v`.
- Update `README.md` and `CHANGELOG.md` when user-facing behavior changes.
- Add or update tests when logic changes.

## Pull request guidance

- Keep pull requests focused and small enough to review.
- Explain whether the change affects UI only, `asm-core` integration, packaging, or docs.
- Document any read-only or export-path safety implications.
