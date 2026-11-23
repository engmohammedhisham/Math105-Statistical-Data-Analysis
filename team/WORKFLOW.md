# Team Workflow

## 1. Repository rules
- Keep the repository **Private** while the project is being prepared and reviewed.
- `main` is the approved, integrated version of the project.
- Each member works on their assigned numbered folder and their own branch.
- Mohammed coordinates the project and reviews/merges Pull Requests.
- Do not push unfinished or unverified work directly to `main`.
- Use the single approved dataset version in `data/processed/`.

## 2. Branch names

Use the branch names already listed in `team/TASK_TRACKER.csv`:

| Member | Branch |
|---|---|
| Mohammed | `data/mohammed-preparation` |
| Saifallah | `analysis/saifallah-descriptive` |
| Alia | `analysis/alia-studytime` |
| Jana | `analysis/jana-correlation` |
| Mariam | `analysis/mariam-gender-comparison` |
| Basmala | `analysis/basmala-failures` |
| Bassel | `analysis/bassel-regression` |

## 3. Work sequence for each member
1. Open the repository in GitHub Desktop and fetch/pull the latest changes from `main`.
2. Create or switch to your assigned branch.
3. Work only in your own numbered folder unless Mohammed approves another change.
4. Save editable source files and final outputs in the correct subfolders.
5. Commit regularly using clear messages, such as `Add G3 descriptive statistics`.
6. Push your branch to GitHub.
7. Open a Pull Request (PR) with `main` as the base branch.
8. Complete the PR checklist and respond to review comments.
9. Mohammed merges the PR after review.

## 4. Pull Request review sequence
Mohammed checks:
1. The correct approved mathematics dataset was used.
2. Files are saved in the member's assigned folder.
3. Editable source files are included where applicable.
4. The statistical method is appropriate and its selection is explained.
5. Assumptions and diagnostics are documented where relevant.
6. Sample size, statistics, p-values, effect sizes, and confidence intervals match the output.
7. Tables and figures match the reported values.
8. Interpretation and limitations are accurate.
9. No private information, passwords, or access tokens are included.

## 5. Task tracking
Update `team/TASK_TRACKER.csv` when your task changes status:
- `Not Started`
- `In Progress`
- `Under Review`
- `Completed`

Add the Pull Request URL and last-updated date when available.

## 6. Avoiding conflicts
- Do not edit another member's files without coordination.
- Do not edit the same `.pptx`, `.xlsx`, or other binary Office file simultaneously.
- Each member submits their own charts, tables, and slide contribution. Mohammed integrates them into the master presentation.
- If `main` changes while you are working, fetch the latest changes and update your branch before opening or completing the PR.
- If Git reports a conflict, do not delete or overwrite files blindly. Ask Mohammed to review the conflict.

## 7. Good commit practice
Use short, specific commit messages:
- `Add data audit and codebook`
- `Add G3 frequency table and histogram`
- `Add studytime group comparison`
- `Add regression diagnostics`

Do not use vague messages such as `update`, `new files`, or `final final`.

## 8. Recommended repository protection
If repository settings allow it, protect `main` by requiring Pull Requests before merging. This is a recommended setting; do not assume it is enabled unless checked in GitHub Settings.
