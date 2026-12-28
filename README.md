# Crack_Sight
CrackSight classifies electroluminescence (EL) images of solar cells as Good or Defective using a PyTorch ResNet18, with MLflow experiment tracking, Optuna tuning, heatmap explanations and a web app.

## Dataset
We use the [ELPV dataset](https://github.com/zae-bayern/elpv-dataset): 2,624 grayscale EL images of solar cells.
Cells with a defect probability above 0.5 are labelled Defective, the rest Good.

| Split | Images |
|---|---|
| Train | 1836 |
| Validation | 394 |
| Test | 394 |

Images are resized to 224x224. Random flips are applied to training images only.

## Run the data loader
    git clone https://github.com/zae-bayern/elpv-dataset
    python -c "from data import get_loaders; get_loaders()"
