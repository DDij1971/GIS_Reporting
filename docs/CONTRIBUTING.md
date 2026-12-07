# Contributing

## Branching and commits

- Use short-lived feature branches.
- Keep pull requests focused and small.
- Include rationale for maintainability and extensibility impacts.

## Definition of done

1. Relevant smoke tests are present and passing.
2. Public functions/classes have clear docstrings.
3. Backward compatibility of FME feature attribute contract is preserved.
4. Documentation is updated when behavior changes.

## Review checklist

- Is FME adapter still thin and stable?
- Is new functionality isolated in src/report_gis modules?
- Are errors returned through RenderResult consistently?
- Is hard-coded project behavior avoided or centralized?

## Coding guidelines

- Prefer pure functions for reusable transformations.
- Avoid introducing FME-specific imports in core modules.
- Keep side effects explicit in adapter and renderer boundaries.

## Release hygiene

- Update CHANGELOG.md for user-visible changes.
- Keep pyproject.toml version aligned with release intent.
- Follow docs/Release_Process.md before tagging a release.
