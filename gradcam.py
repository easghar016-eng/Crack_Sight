"""Load CrackSight, predict one cell image and draw a Grad-CAM heatmap."""
from pathlib import Path

import numpy as np
import torch
from PIL import Image
from torch import nn
from torchvision import models, transforms

CLASSES = ["Good", "Defective"]  # 0 = Good, 1 = Defective
MODEL_PATH = Path(__file__).parent / "model.pth"

# Must match test_tf in data.py
preprocess = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225]),
])


def load_model(path=MODEL_PATH):
    model = models.resnet18(weights=None)
    model.fc = nn.Linear(model.fc.in_features, 2)
    # model.pth is saved in 16-bit; load_state_dict copies it into 32-bit layers
    model.load_state_dict(torch.load(path, map_location="cpu", weights_only=True))
    return model.eval()


def predict(model, image):
    """Return (class index, confidence, Grad-CAM map with values 0 to 1)."""
    x = preprocess(image.convert("RGB")).unsqueeze(0)

    # Forward pass in two parts, so we keep the last convolution features
    x = model.maxpool(model.relu(model.bn1(model.conv1(x))))
    features = model.layer4(model.layer3(model.layer2(model.layer1(x))))
    logits = model.fc(torch.flatten(model.avgpool(features), 1))

    probs = logits.softmax(1)[0].detach()
    label = int(probs.argmax())

    # Grad-CAM: weight each feature map by its average gradient
    grads = torch.autograd.grad(logits[0, label], features)[0]
    weights = grads.mean(dim=(2, 3), keepdim=True)
    cam = torch.relu((weights * features).sum(1))[0]
    cam = cam / (cam.max() + 1e-8)

    return label, float(probs[label]), cam.detach().numpy()


def overlay(image, cam, strength=0.6):
    """Paint the heatmap on the image: stronger area = more red/yellow."""
    image = image.convert("RGB")
    heat = Image.fromarray(np.uint8(cam * 255)).resize(image.size, Image.BILINEAR)
    heat = np.asarray(heat, dtype=np.float32)[..., None] / 255
    color = np.concatenate(
        [np.ones_like(heat), heat, np.zeros_like(heat)], axis=2) * 255
    alpha = heat * strength
    mixed = np.asarray(image, dtype=np.float32) * (1 - alpha) + color * alpha
    return Image.fromarray(np.uint8(mixed))
