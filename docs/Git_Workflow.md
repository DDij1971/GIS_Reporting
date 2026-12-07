# Git Workflow (Kort)

Deze handleiding beschrijft de standaard Git-stappen voor dit project.

Voor een ultra-korte copy-paste versie: zie docs/Git_Cheat_Sheet.md.

## 1. Eenmalig: eerste push naar GitHub

Voer uit in de projectmap.

```powershell
git init
git add -A
git commit -m "Initial commit: refactor, docs, CI, presentations"
git branch -M main
git remote add origin https://github.com/<org-of-user>/<repo>.git
git push -u origin main
```

Controle:

```powershell
git remote -v
git branch
git status
```

## 2. Standaard flow bij wijzigingen

### Stap 1: update main

```powershell
git checkout main
git pull --rebase origin main
```

### Stap 2: maak branch

```powershell
git checkout -b feature/<korte-naam>
```

### Stap 3: werk en test lokaal

```powershell
python -m pytest -q
```

### Stap 4: commit wijzigingen

```powershell
git add -A
git commit -m "feat: korte omschrijving"
```

### Stap 5: push branch

```powershell
git push -u origin feature/<korte-naam>
```

### Stap 6: Pull Request

- Maak PR van feature-branch naar `main`.
- Merge pas nadat CI groen is.

### Stap 7: opschonen na merge

```powershell
git checkout main
git pull --rebase origin main
git branch -d feature/<korte-naam>
git push origin --delete feature/<korte-naam>
```

## 3. Release flow

Zie ook: docs/Release_Process.md

```powershell
git checkout main
git pull --rebase origin main
git tag v0.1.0
git push origin v0.1.0
```

Maak daarna een GitHub Release op basis van de tag en `CHANGELOG.md`.

## 4. Naming conventions

## Branch namen

Gebruik lowercase en koppeltekens.

- `feature/<korte-naam>`
- `fix/<korte-naam>`
- `docs/<korte-naam>`
- `chore/<korte-naam>`
- `refactor/<korte-naam>`

Voorbeelden:

- `feature/add-image-filter-options`
- `fix/pdf-conversion-error-handling`
- `docs/update-fme-validation-checklist`

## Commit conventie

Gebruik prefix + korte beschrijving.

- `feat: ...`
- `fix: ...`
- `docs: ...`
- `refactor: ...`
- `test: ...`
- `chore: ...`

Voorbeelden:

- `feat: add static map fallback handling`
- `fix: handle missing template variable as UndefinedError`
- `docs: add operations runbook`

## 5. Teamafspraken

1. Werk nooit direct op `main`.
2. Gebruik altijd branch + PR.
3. Houd commits klein en logisch.
4. Zorg dat tests en CI groen zijn voor merge.
5. Werk changelog en documentatie bij bij functionele wijzigingen.
