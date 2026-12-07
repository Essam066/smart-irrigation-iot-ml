# Human Activity Recognition — Phase 1 (Software-only)

**Course:** ML 402331 — IoT Machine Learning Project  
**Student:** Essam Taha  
**University ID:** 2410014  
**Selected assignment idea:** #6 — Human Activity Recognition  
**Track:** Software-only (subject to instructor approval)

## Project
Classify six activities (walking, walking upstairs, walking downstairs, sitting, standing, laying) from smartphone accelerometer and gyroscope data.

**Public dataset:** [UCI Human Activity Recognition Using Smartphones](https://archive.ics.uci.edu/dataset/240/human+activity+recognition+using+smartphones). It contains 10,299 labeled records and 561 derived features.

**Research question:** How accurately can machine-learning models classify daily human activities from smartphone accelerometer and gyroscope features in a public sensor dataset?

## Phase 1 files
- `Phase1_Proposal_HAR.md` — proposal text, data plan and three related works.
- `Phase1_Starter_Linear_Regression.ipynb` — single-code-cell introductory linear regression using the public diabetes dataset, as required for Phase 1.
- `Phase1_One_Cell_Code.py` — same code in a regular Python file.

Open the notebook in [Google Colab](https://colab.research.google.com/drive/1Ebc5vA9Eep6Ud-BgL24rx6hokR14JUyd?authuser=2) and run its code cell.

**Scope:** Phase 1 only. The HAR classifier, simulated streaming, model comparisons and final demonstration belong to later phases. No hardware is needed.

## Phase 2 — Data and baseline models

[Phase 2 files and instructions](Phase2/README.md) | [Open Phase 2 in Google Colab](https://colab.research.google.com/github/Essam066/smart-irrigation-iot-ml/blob/main/Phase2/Phase2_HAR.ipynb)

The notebook trains logistic regression, L2 (Ridge-style) and L1 (Lasso-style) classifiers, uses subject-grouped five-fold validation, and includes a data replay simulator. See the Phase 2 folder for results and dataset preparation.
