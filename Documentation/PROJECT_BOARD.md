# Project board

Create one GitHub Project for this repository with these status columns:

`Backlog → Todo → In Progress → In Review → Testing → Done`

Use the repository's Issues as cards. Each issue should name its member, priority, agreed deadline, related module, and acceptance criteria. Suggested labels: `2D`, `3D`, `UI`, `Animation`, `Integration`, `Bug`, `Documentation`, `Enhancement`, `High Priority`.

## Starter task allocation

Create one issue per row (titles below are ready to copy). Use the member table in [TEAM_AND_WORKFLOW.md](TEAM_AND_WORKFLOW.md) for ownership. Set exact due dates with the team; this project brief did not provide calendar dates.

| Issue title | Owner | Priority | Module | Acceptance criteria |
| --- | --- | --- | --- | --- |
| Wire launcher to simulation contracts | Member 1 | High | `main.py`, `UI/` | Menu returns cleanly; only the selected engine is started |
| Draw 2D bodies and orbital paths | Member 2 | High | `2D/` | Sun, eight planets, and orbit paths are visible |
| Animate 2D orbits and controls | Member 3 | High | `2D/` | Movement, pause, reset, and speed controls work |
| Create 3D Sun and planet models | Member 4 | High | `3D/` | Sun and eight planet entities appear |
| Animate 3D orbit and rotation | Member 5 | High | `3D/` | Planets orbit and rotate at distinct rates |
| Add 3D lighting and Saturn rings | Member 6 | Medium | `3D/`, `Assets/` | Lighting, appearance, and rings are visible |
| Build menu and planet navigation | Member 7 | High | `UI/` | User can start a mode and return to the menu |
| Load planet facts and show info panel | Member 8 | Medium | `Data/`, `UI/` | Selecting a planet displays its facts |
| Add smoke checks and fix one issue | Member 9 | Medium | `2D/`, `3D/`, `UI/` | Documented checks run and a code fix is merged |
| Add in-app help view and demo materials | Member 10 | Low | `UI/`, `Documentation/` | Help view is reachable; report/demo explains running the project |

## Project Manager setup

1. Add all 10 members as repository collaborators.
2. Create `develop` from `main` and use it as the PR base.
3. Create the Project board and status field with the six columns above; add this repository as its source.
4. Create the suggested labels if they are useful for filtering.
5. Create the 10 issues from the table, assign actual GitHub accounts, agree exact due dates, then add them to the board.
6. In repository Settings, protect `main` from direct pushes and require PR review. Protect `develop` with PR review if practical.
7. Review PRs into `develop`; promote to `main` after the integrated version is stable.

The connected GitHub tools can create repository files, branches, and issues, but do not expose Project board, label, collaborator, or branch protection administration. Those final settings are listed here for the Project Manager to apply in GitHub.
