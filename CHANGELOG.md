# Changelog

## Fixes from earlier feedback (Milestone 4)

- **Peer review (@Yuxue-Zhu):** the report did not explain the use of StandardScaler.
  Explained why, which features are scaled and how leakage is prevented.
  (Issue [#91](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-41-Mortality-In-Heart-Failure-Patients/issues/91),
  commit [0b06b07](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-41-Mortality-In-Heart-Failure-Patients/commit/0b06b07))
- **Peer review (@Yuxue-Zhu):** overfitting was not assessed.
  Added a train vs. validation table and discussion.
  (Issue [#92](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-41-Mortality-In-Heart-Failure-Patients/issues/92),
  commit [072652a](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-41-Mortality-In-Heart-Failure-Patients/commit/072652a))
- **Peer review (@Yuxue-Zhu):** the report listed the group name as author.
  Listed the individual authors.
  (Issue [#93](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-41-Mortality-In-Heart-Failure-Patients/issues/93),
  commit [69fd245](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-41-Mortality-In-Heart-Failure-Patients/commit/69fd245))
- **Peer review (@rachelyan419):** code was visible in the rendered report.
  Hid the code.
  (Issue [#120](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-41-Mortality-In-Heart-Failure-Patients/issues/120),
  commit [8b99748](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-41-Mortality-In-Heart-Failure-Patients/commit/8b99748))
- **TA, Milestone 2:** the README did not say how to open the report from the command line.
  Added the commands.
  (Issue [#83](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-41-Mortality-In-Heart-Failure-Patients/issues/83),
  commit [7b13856](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-41-Mortality-In-Heart-Failure-Patients/commit/7b13856))
- **Peer review (@rachelyan419):** the test command in the README failed.
  Changed it to `uv run python -m pytest`.
  (Issue [#99](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-41-Mortality-In-Heart-Failure-Patients/issues/99),
  commit [d11b6a9](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-41-Mortality-In-Heart-Failure-Patients/commit/d11b6a9))
- **Peer review (@Jiyuan-Wong):** the report did not describe the follow-up period.
  Added its length and explained what `DEATH_EVENT = 0` means and its limitation.
  (Issue [#116](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-41-Mortality-In-Heart-Failure-Patients/issues/116),
  commit [d3e6d11](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-41-Mortality-In-Heart-Failure-Patients/commit/d3e6d11))
- **Peer review (@Jiyuan-Wong):** only mean cross-validation scores were reported.
  Added the standard deviation across folds and discussed it.
  (Issue [#117](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-41-Mortality-In-Heart-Failure-Patients/issues/117),
  commit [a86b811](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-41-Mortality-In-Heart-Failure-Patients/commit/a86b811))
- **Peer review (@Jiyuan-Wong, @rachelyan419):** the baseline and the model were not compared on the same data.
  Added the Dummy Classifier to the test-set results and discussion.
  (Issue [#115](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-41-Mortality-In-Heart-Failure-Patients/issues/115),
  commit [8e2706b](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-41-Mortality-In-Heart-Failure-Patients/commit/8e2706b))