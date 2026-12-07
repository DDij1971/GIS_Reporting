# Git Cheat Sheet

Snelle copy-paste gids voor dagelijkse Git handelingen.

## Eerste keer pushen

```powershell
git init
git add -A
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/<org-of-user>/<repo>.git
git push -u origin main
```

## Nieuwe wijziging starten

```powershell
git checkout main
git pull --rebase origin main
git checkout -b feature/<korte-naam>
```

## Committen en pushen

```powershell
git add -A
git commit -m "feat: korte omschrijving"
git push -u origin feature/<korte-naam>
```

## Na PR merge opruimen

```powershell
git checkout main
git pull --rebase origin main
git branch -d feature/<korte-naam>
git push origin --delete feature/<korte-naam>
```

## Release tag maken

```powershell
git checkout main
git pull --rebase origin main
git tag v0.1.0
git push origin v0.1.0
```

## Handige checks

```powershell
git status
git branch
git remote -v
git log --oneline -10
```

## Naamconventies

Branches:
- feature/<korte-naam>
- fix/<korte-naam>
- docs/<korte-naam>
- chore/<korte-naam>
- refactor/<korte-naam>

Commits:
- feat: ...
- fix: ...
- docs: ...
- refactor: ...
- test: ...
- chore: ...
