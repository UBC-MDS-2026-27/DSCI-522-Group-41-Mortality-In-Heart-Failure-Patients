# Changelog

## Fixes from earlier feedback (Milestone 4)

- **Peer review (@Yuxue-Zhu):** The report did not explain the use of StandardScaler.
  - Explained why scaling was used, which features were scaled, and how data leakage was prevented.
  - Issue [#91](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-41-Mortality-In-Heart-Failure-Patients/issues/91), commit [0b06b07](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-41-Mortality-In-Heart-Failure-Patients/commit/0b06b07).

- **Peer review (@Yuxue-Zhu):** Overfitting was not assessed.
  - Added a training-versus-validation table and discussion.
  - Issue [#92](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-41-Mortality-In-Heart-Failure-Patients/issues/92), commit [072652a](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-41-Mortality-In-Heart-Failure-Patients/commit/072652a).

- **Peer review (@Yuxue-Zhu):** The report listed the group name as author.
  - Listed the individual authors.
  - Issue [#93](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-41-Mortality-In-Heart-Failure-Patients/issues/93), commit [69fd245](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-41-Mortality-In-Heart-Failure-Patients/commit/69fd245).

- **Peer review (@rachelyan419):** Code was visible in the rendered report.
  - Hid the code in the rendered report.
  - Issue [#120](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-41-Mortality-In-Heart-Failure-Patients/issues/120), commit [8b99748](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-41-Mortality-In-Heart-Failure-Patients/commit/8b99748).

- **TA, Milestone 2:** The README did not say how to open the report from the command line.
  - Added the commands for opening the report.
  - Issue [#83](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-41-Mortality-In-Heart-Failure-Patients/issues/83), commit [7b13856](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-41-Mortality-In-Heart-Failure-Patients/commit/7b13856).

- **Peer review (@rachelyan419):** The test command in the README failed.
  - Changed it to `uv run python -m pytest`.
  - Issue [#99](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-41-Mortality-In-Heart-Failure-Patients/issues/99), commit [d11b6a9](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-41-Mortality-In-Heart-Failure-Patients/commit/d11b6a9).

- **Peer review (@Jiyuan-Wong):** The report did not describe the follow-up period.
  - Added its length and explained what `DEATH_EVENT = 0` means and its limitation.
  - Issue [#116](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-41-Mortality-In-Heart-Failure-Patients/issues/116), commit [d3e6d11](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-41-Mortality-In-Heart-Failure-Patients/commit/d3e6d11).

- **Peer review (@Jiyuan-Wong):** Only mean cross-validation scores were reported.
  - Added the standard deviation across folds and discussed it.
  - Issue [#117](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-41-Mortality-In-Heart-Failure-Patients/issues/117), commit [a86b811](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-41-Mortality-In-Heart-Failure-Patients/commit/a86b811).
