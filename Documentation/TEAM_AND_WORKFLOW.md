# Team and workflow

## Responsibilities

| Member | Focus | Code contribution |
| --- | --- | --- |
| 1 | Project manager and integration | Maintain launcher and connect the mode entry points |
| 2 | 2D drawing | Draw the Sun, planets, and orbital paths in `2D/` |
| 3 | 2D animation | Add movement and play, pause, reset, and speed controls in `2D/` |
| 4 | 3D modeling | Build the Sun and planet entities in `3D/` |
| 5 | 3D animation | Add orbital and axial rotation in `3D/` |
| 6 | 3D appearance | Implement lighting, colors, textures, and Saturn's rings in `3D/` |
| 7 | User interface | Implement the main menu and navigation in `UI/` |
| 8 | Planet information | Load planet data and implement the information panel in `Data/` and `UI/` |
| 9 | Testing and quality | Add runnable checks and fix a code issue in a simulation or UI module |
| 10 | Documentation and presentation | Implement a small in-app help/about view in `UI/`, plus the report/demo |

Replace Member numbers with names and GitHub usernames when the team is known. Give each person an issue and code deliverable.

## Branches and reviews

- `main`: stable release only.
- `develop`: shared integration branch.
- Work branches: `feature/<issue-number>-<short-name>`; use `docs/<issue-number>-<short-name>` for documentation-led work that also includes its code contribution.
- Open every work branch as a pull request into `develop`. The Project Manager reviews and merges.
- Never push directly to `main`. Promote `develop` to `main` when the team agrees the project is stable.

GitHub branch protection should require pull requests for `main` and `develop`; make the Project Manager the only required approver if the account or team plan supports that setting.

## Member commands

```bash
git clone https://github.com/abdulrahman-elhanafy/Solar-System-Simulation.git
cd Solar-System-Simulation
git switch develop
git pull origin develop
git switch -c feature/<issue-number>-<short-name>
# edit, then:
git add <files>
git commit -m "Implement <task>"
git push -u origin feature/<issue-number>-<short-name>
```
Open a PR from the pushed branch into `develop`, link its issue, and note how you checked it.
