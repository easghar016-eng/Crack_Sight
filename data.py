import pandas as pd
from PIL import Image
from torch.utils.data import Dataset, DataLoader
from torchvision import transforms

folder = "elpv-dataset/src/elpv_dataset/data"

basic = [
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225]),
]
train_tf = transforms.Compose([transforms.RandomHorizontalFlip(),
                               transforms.RandomVerticalFlip()] + basic)
test_tf = transforms.Compose(basic)

class SolarData(Dataset):
    def __init__(self, csv_file, tf):
        self.df = pd.read_csv(csv_file)
        self.tf = tf

    def __len__(self):
        return len(self.df)

    def __getitem__(self, i):
        row = self.df.iloc[i]
        image = Image.open(f"{folder}/{row['path']}").convert("RGB")
        return self.tf(image), int(row["label"])

def get_loaders(batch_size=32):
    train = DataLoader(SolarData("train.csv", train_tf), batch_size, shuffle=True)
    val = DataLoader(SolarData("val.csv", test_tf), batch_size)
    test = DataLoader(SolarData("test.csv", test_tf), batch_size)
    return train, val, test
