# Phase 2 — Human Activity Recognition (software-only)

Continues the Phase 1 HAR proposal in this repository.

## Run
[Open the Phase 2 notebook in Colab](https://colab.research.google.com/github/Essam066/smart-irrigation-iot-ml/blob/main/Phase2/Phase2_HAR.ipynb) and select Runtime > Run all. If dataset.csv is missing, it downloads and converts the official UCI archive. Alternatively, locally run:

```bash
pip install pandas numpy scikit-learn matplotlib
python prepare_dataset.py
python stream_simulator.py --limit 5 --delay 0.5
```

Then open Phase2_HAR.ipynb and run all cells. The CSV is generated from the official source to avoid committing a 65 MB dataset. It is included in the course submission ZIP.

## Results
The notebook uses 561 sensor features and the original 7,352/2,947 subject-separated training/test split, with 5-fold GroupKFold validation. Test accuracies: baseline 94.57%, Ridge (L2 logistic) 96.13%, Lasso (L1 logistic) 96.03%. Lasso had the highest mean CV accuracy (94.36%). Full results are in model_results.csv.

The stream script replays actual UCI feature windows as JSON; it is a software simulation, not hardware collection.

Dataset source: https://doi.org/10.24432/C54S4K
Anguita et al. (2013), A Public Domain Dataset for Human Activity Recognition Using Smartphones, ESANN 2013. See DATASET_SOURCE.txt.

AI disclosure: ChatGPT assisted with preparing the code, data conversion, model evaluation and documentation.
