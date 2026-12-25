# Presentation Workspace

## Purpose
Prepare the integrated Math 105 Statistical Data Analysis presentation from the approved Python results and the interactive amCharts dashboard.

## Official required sections
The Master Plan specifies these eight sections:
1. Title Slide
2. Delegation of Responsibilities
3. Research Question
4. Background Information
5. Methodology
6. Results
7. Discussion
8. References

## Suggested 12-slide structure
1. Title and team members.
2. Delegation of responsibilities.
3. Research question, objectives, and hypotheses.
4. Dataset, source, sample, and selected variables.
5. Data preparation and quality audit.
6. Descriptive statistics: G3 distribution.
7. Studytime and absences analyses.
8. F versus M comparison.
9. Previous-failures comparison and post-hoc results.
10. Multiple regression and diagnostics.
11. Exploratory machine learning, integrated discussion, limitations, and conclusion.
12. References and questions.

The order may be adjusted to match the instructor's rubric. The deck should target a 15-minute presentation followed by 5 minutes of Q&A. There are seven presenters; distribute speaking time deliberately and avoid duplicate explanations.

## Evidence and design rules
- Use `reports/FINAL_RESULTS.md` as the approved narrative source.
- Use only figures and tables from `results/` or the relevant member folders.
- Use the amCharts dashboard as an interactive companion/demo; do not paste a screenshot and describe it as a live dashboard.
- Every displayed number must match the current CSV outputs.
- Keep chart titles, axes, units, sample sizes, confidence intervals, and effect sizes readable.
- Explain that the dataset is observational and that associations are not causes.
- Mention that the ML model is exploratory and not externally validated.
- Keep the free amCharts attribution visible.
- State clearly that Python replaces SPSS in the active statistical workflow; do not claim SPSS or Jamovi was used.
- Describe Python 3.13.5, pandas, NumPy, SciPy, statsmodels, scikit-learn, and Matplotlib as the computational stack; describe amCharts 5 as the JavaScript visualization layer.
- If the course rubric explicitly mandates SPSS output, note that instructor acceptance of the Python substitution is still required.

## File locations
- Working draft: `presentation/draft/`
- Approved final deck: `presentation/final/`
- Individual charts, tables, and slide contributions: each member's `results/` and `report/` folders.

## Final presentation review
- [ ] All eight required sections are present.
- [ ] The mathematics dataset (`student-mat.csv`) is identified correctly.
- [ ] Team roles and presenter order are accurate and approved.
- [ ] Every table and figure is traceable to a current analysis file.
- [ ] Statistical tests, assumptions, p-values, confidence intervals, and effect sizes are described accurately.
- [ ] Holm correction and the small gender effect are explained honestly.
- [ ] Previous failures are presented as the strongest observed association, not as a causal claim.
- [ ] Regression diagnostics and HC3 robust inference are summarized accurately.
- [ ] ML limitations and absence of external validation are stated.
- [ ] References and dataset attribution are included.
- [ ] Speaker notes are complete and the full deck is rehearsed within 15 minutes.

## Folder-to-presentation prompt
Use `presentation/ANIMATED_PRESENTATION_PROMPT.md` when uploading this project folder to an AI presentation tool. It contains the source-of-truth hierarchy, exact result values, required sections, animation direction, speaker-note requirements, and final QC checklist.
