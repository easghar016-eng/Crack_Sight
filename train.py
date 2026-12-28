import torch
from torch import nn
from torchvision import models
from sklearn.metrics import f1_score
from data import get_loaders

device = "cuda" if torch.cuda.is_available() else "cpu"

def train_model(lr=0.0001, batch_size=32, epochs=8):
    torch.manual_seed(42)
    train_loader, val_loader, _ = get_loaders(batch_size)

    model = models.resnet18(weights="DEFAULT")
    model.fc = nn.Linear(model.fc.in_features, 2)
    model.to(device)

    loss_fn = nn.CrossEntropyLoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=lr)
    best_f1 = 0

    for epoch in range(epochs):
        model.train()
        for images, labels in train_loader:
            images, labels = images.to(device), labels.to(device)
            optimizer.zero_grad()
            loss = loss_fn(model(images), labels)
            loss.backward()
            optimizer.step()

        model.eval()
        preds, truth = [], []
        with torch.no_grad():
            for images, labels in val_loader:
                output = model(images.to(device))
                preds += output.argmax(1).cpu().tolist()
                truth += labels.tolist()

        f1 = f1_score(truth, preds)
        print("epoch", epoch + 1, "val F1:", round(f1, 3))

        if f1 > best_f1:
            best_f1 = f1
            torch.save(model.state_dict(), "model.pth")

    return best_f1
