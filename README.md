# ☀️ CrackSight — Solar Cell Defect Detection

**An AI-powered system for detecting defects in solar cells using Deep Learning and Electroluminescence (EL) Imaging.**

CrackSight is a Computer Vision project developed as part of the **Programming for AI (PAI)** course. It uses a pretrained ResNet18 model to classify solar cell images as **Good** or **Defective**, helping make solar cell inspection faster and more efficient.

---

## 📌 Project Overview

Solar panels can appear perfectly functional while containing internal cracks or defects that reduce their efficiency and electricity output.

Traditional inspection methods can be time-consuming and require specialised expertise. CrackSight addresses this problem by using Deep Learning to automatically analyse Electroluminescence (EL) images and identify potentially defective solar cells.

The system provides:
- Automated solar cell defect classification.
- Good or Defective predictions.
- Confidence scores for predictions.
- A simple, interactive web interface for image uploads.

## 🎯 Project Objectives

- Develop an AI-based solar cell defect detection system.
- Apply transfer learning using a pretrained ResNet18 architecture.
- Optimise model hyperparameters using Optuna.
- Track training experiments and model performance using MLflow.
- Deploy an interactive application using Streamlit.

## 📂 Dataset

The project uses the publicly available **[ELPV Dataset](https://github.com/zae-bayern/elpv-dataset)**.

The dataset contains:
- **2,624** grayscale Electroluminescence images of solar cells.
- Images capturing internal defects that may not be visible through ordinary visual inspection.
- Defect probability annotations used to create binary classification labels.

### Classification Labels

| Defect Probability | Classification |
|---|---|
| ≤ 0.5 | Good (0) |
| > 0.5 | Defective (1) |

### Dataset Distribution

| Dataset Split | Number of Images |
|---|---:|
| Training | 1,836 |
| Validation | 394 |
| Testing | 394 |
| **Total** | **2,624** |

The dataset is divided into training, validation and testing subsets to evaluate the model on both seen and unseen images.

## ⚙️ Methodology & Workflow

CrackSight follows a structured Deep Learning pipeline:

**1. Data Preprocessing**
- Load and organise EL images.
- Resize images to 224 × 224 pixels.
- Apply image transformations and augmentation, including flipping, to improve generalisation.

**2. Dataset Splitting**

Divide the dataset into training, validation and testing sets using fixed splits for consistent evaluation.

**3. Model Development**

Use **ResNet18**, a convolutional neural network pretrained on ImageNet.

Transfer learning is applied by adapting the pretrained model for binary solar cell defect classification.

**4. Hyperparameter Optimisation**

Use **Optuna** to explore hyperparameter configurations and identify settings that improve model performance.

**5. Experiment Tracking**

Use **MLflow** to record experiments, training configurations, evaluation metrics and model information.

**6. Model Evaluation**

Evaluate the trained model using accuracy, precision, recall and F1-score.

**7. Web Application**

Integrate the trained model into a Streamlit application, allowing users to upload an EL image and receive a prediction with its confidence score.

## 🧠 Model Architecture

| Component | Description |
|---|---|
| Architecture | ResNet18 |
| Learning Approach | Transfer Learning |
| Pretrained Weights | ImageNet |
| Input Resolution | 224 × 224 |
| Task | Binary Classification |
| Output Classes | Good / Defective |
| Training Duration | 8 Epochs |
| Model Selection | Best Validation F1-score |
| Weight Precision | 16-bit |

The model is fine-tuned on the ELPV dataset, and the checkpoint achieving the best validation F1-score is selected as the final model.

## 📊 Evaluation Metrics

The model is evaluated using four standard classification metrics:

| Metric | Purpose |
|---|---|
| Accuracy | Overall percentage of correct predictions. |
| Precision | How many predicted defective cells are actually defective. |
| Recall | How many actual defective cells the model successfully identifies. |
| F1-Score | Balance between precision and recall. |

**Why Recall Matters:**

In solar cell inspection, missing a defective cell can lead to undetected damage. Therefore, recall is particularly important when evaluating CrackSight.

### Model Results

| Accuracy | Precision | Recall | F1-Score |
|---|---|---|---|
| To be updated | To be updated | To be updated | To be updated |

*Final evaluation results will be added after testing the trained model.*

## 🖥️ Web Application

CrackSight includes an interactive web application developed using Streamlit.

**Application Workflow:**

1. Upload an Electroluminescence image of a solar cell.
2. The image is preprocessed automatically.
3. The trained ResNet18 model analyses the image.
4. The application displays the predicted classification.
5. A confidence score is provided alongside the prediction.

**Output Classes:**
- 🟢 Good
- 🔴 Defective

## 🗂️ Project Structure

```text
Crack_Sight/
│
├── data.py              # Dataset loading and preprocessing
├── train.py             # Model training pipeline
├── app.py               # Streamlit web application
│
├── train.csv            # Training dataset split
├── val.csv              # Validation dataset split
├── test.csv             # Testing dataset split
│
├── model.pth            # Trained model weights
├── requirements.txt     # Project dependencies
│
└── README.md            # Project documentation
```

## 🛠️ Technologies & Tools

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| PyTorch | Deep Learning model development |
| ResNet18 | Image classification architecture |
| Optuna | Hyperparameter optimisation |
| MLflow | Experiment tracking |
| Streamlit | Interactive web application |
| NumPy | Numerical operations |
| Pandas | Data handling |

## 🚀 Installation & Execution

Follow these steps to run CrackSight locally.

**1. Clone the repository**

```bash
git clone https://github.com/malaikahanif35-star/Crack_Sight.git
```

**2. Navigate to the project directory**

```bash
cd Crack_Sight
```

**3. Install the required dependencies**

```bash
pip install -r requirements.txt
```

**4. Launch the Streamlit application**

```bash
streamlit run app.py
```

The application will open in your default browser.

## ⚠️ Limitations

- The system is designed specifically for Electroluminescence (EL) images of individual solar cells.
- It is not designed to analyse ordinary mobile phone photographs of solar panels.
- Predictions are based on the patterns learned from the ELPV dataset.
- The model's predictions should be treated as an assistance tool, not a replacement for professional inspection.
- Final defect assessments should be confirmed by a qualified technician.

## 🌱 Expected Impact

CrackSight aims to support faster and more accessible solar cell inspection through Artificial Intelligence.

By automating the initial identification of defective cells, the system can help technicians identify potentially damaged cells, reduce manual inspection effort and support better solar panel maintenance.

## 👥 Project Team

| Team Member | Responsibility |
|---|---|
| Ayma | Data Preparation & Dataset Handling |
| Abiha Younas | Model Development |
| [Team Member Name] | Hyperparameter Optimisation & MLflow |
| [Team Member Name] | Streamlit Web Application |
| [Team Member Name] | Testing & Evaluation |

## 🎓 Academic Information

**Course:** Programming for AI (PAI)  
**Project:** Solar Cell Defect Detection  
**Project Name:** CrackSight  
**Degree:** BS Artificial Intelligence  

---

*CrackSight — Making Solar Cell Inspection Smarter with AI.* ☀️
