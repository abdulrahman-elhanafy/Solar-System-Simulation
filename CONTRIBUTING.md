# Contributing

Thanks for helping with the Solar System Simulation. Keep changes small so the team can integrate them during the one-week project.

## Workflow

1. Choose or create a GitHub Issue. Every member should contribute code as well as their role's main deliverable.
2. Start from the latest `develop` branch and create a focused branch:
   `git switch develop && git pull && git switch -c feature/<issue-number>-<short-name>`
3. Make changes only for that issue. Run the relevant mode or check your module.
4. Push your branch and open a pull request into `develop`. Link the issue with `Closes #<number>`.
5. The Project Manager reviews and merges pull requests. Do not push directly to `main`.
6. Merge `develop` into `main` only after the team confirms the project is stable.

## Pull request expectations

- Use a clear title and link a related issue.
- Explain the change, list affected files, and describe how it was checked.
- Keep one issue's work in each pull request.
- Do not merge until the Project Manager approves and the change has been tested.

## Python style

- Follow PEP 8 and use descriptive `snake_case` names.
- Add docstrings to public functions and important classes.
- Keep UI, simulation, and shared data responsibilities separate.
- Avoid unnecessary globals and duplicate logic.
- Handle errors at module boundaries; do not silently swallow exceptions.
- Keep shared interfaces stable and discuss changes in the issue before editing another member's module.

## Useful commands

```bash
git clone https://github.com/abdulrahman-elhanafy/Solar-System-Simulation.git
cd Solar-System-Simulation
git switch develop
git pull
git switch -c feature/<issue-number>-<short-name>
git add <files>
git commit -m "Add <short description>"
git push -u origin feature/<issue-number>-<short-name>
```
