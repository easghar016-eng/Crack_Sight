# ☀️ CrackSight

A solar panel can look perfectly fine and still have damaged cells inside.
CrackSight looks at an electroluminescence (EL) image of a cell and tells you whether it is **Good** or **Defective**.

**Live app:** _link coming_

## How it works
EL image → resize to 224x224 → ResNet18 → Good / Defective + confidence

## Dataset
[ELPV](https://github.com/zae-bayern/elpv-dataset): 2,624 grayscale images of solar cells.
A defect probability above 0.5 counts as Defective (1,803 Good, 821 Defective).

| Split | Images |
|---|---|
| Train | 1836 |
| Validation | 394 |
| Test | 394 |

## Model
ResNet18 pretrained on ImageNet, fine-tuned on solar cell images for 8 epochs.
The best epoch is picked by validation F1. Weights are saved in 16-bit to keep the file small.

## Files
| File | What it does |
|---|---|
| `data.py` | Loads and prepares the images |
| `train.py` | Trains the model |
| `train.csv`, `val.csv`, `test.csv` | Fixed data splits |
| `model.pth` | Trained model |

## Built with
PyTorch · Optuna · MLflow · Streamlit

## Results
| Accuracy | Precision | Recall | F1 |
|---|---|---|---|
| – | – | – | – |

## Run it
    git clone https://github.com/malaikahanif35-star/Crack_Sight.git
    cd Crack_Sight
    pip install -r requirements.txt
    streamlit run app.py

## Limitations
Works only on EL images of single cells, not normal phone photos.
A technician should confirm the result.

## Team
- Ayma: Data
- AbeehaYounas: Model
- _name_: Optuna and MLflow
- _name_: Web app
- _name_: Testing
