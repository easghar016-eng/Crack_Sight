# ☀️ CrackSight

A solar panel can look perfectly fine and still have damaged cells inside.
CrackSight looks at an electroluminescence (EL) image of a cell and tells you whether it is **Good** or **Defective**, shows its confidence, and draws a Grad-CAM heatmap of the areas behind the decision.

**Live app:** _link coming_

## How it works
EL image → resize to 224x224 → ResNet18 → Good / Defective + confidence + Grad-CAM heatmap

## Dataset
[ELPV](https://github.com/zae-bayern/elpv-dataset): 2,624 grayscale images of solar cells.
A defect probability above 0.5 counts as Defective (1,803 Good, 821 Defective).

| Split | Images |
|---|---|
| Train | 1836 |
| Validation | 394 |
| Test | 394 |

## Model
ResNet18 pretrained on ImageNet, fine-tuned on solar cell images for 8 epochs per run.
Optuna ran 8 trials (learning rate and batch size), tracked with MLflow.
The best MLflow run (learning rate 0.00014, batch size 16) is a different set of weights
from the `model.pth` used by the app. The results below are for the app's `model.pth`. Weights are saved in 16-bit to keep the file small.

## Files
| File | What it does |
|---|---|
| `data.py` | Loads and prepares the images |
| `app.py` | Streamlit web app |
| `gradcam.py` | Loads the model, predicts and draws the heatmap |
| `train.py` | Trains the model |
| `train.csv`, `val.csv`, `test.csv` | Fixed data splits |
| `model.pth` | Trained model |

## Built with
PyTorch · Optuna · MLflow · Streamlit

## Results
| Accuracy | Precision | Recall | F1 |
|---|---|---|---|
| 85.8% | 76.8% | 78.0% | 77.4% |

Measured on the 394 test images. Precision, recall and F1 are for the Defective class.
The model found 96 of 123 defective cells and missed 27.

## Run it
    git clone https://github.com/malaikahanif35-star/Crack_Sight.git
    cd Crack_Sight
    pip install -r requirements.txt
    streamlit run app.py

## Limitations
Works only on EL images of single cells, not normal phone photos.
It can miss defective cells, so a Good result does not guarantee a healthy cell.
The heatmap is approximate. A technician should confirm the result.

## Team
- Ayma: Data
- Abeeha: Model
- _name_: Optuna and MLflow
- _name_: Web app
- _name_: Testing
