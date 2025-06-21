# Baixando o dataset Stanford Cars do Kaggle usando kagglehub
# import kagglehub

# path = kagglehub.dataset_download("eduardo4jesus/stanford-cars-dataset")

# print("Path to dataset files:", path)

# Carregando as anotações .mat
import scipy.io
import os

base_path = 'dataset/stanford-cars'

annos_path = os.path.join(base_path, 'car_devkit', 'devkit', 'cars_train_annos.mat')
meta_path = os.path.join(base_path, 'car_devkit', 'devkit', 'cars_meta.mat')

train_annos = scipy.io.loadmat(annos_path)['annotations'][0]
classes_meta = scipy.io.loadmat(meta_path)['class_names'][0]

# Extrair para lista de (imagem, label)
# Criando dataset customizado

from torch.utils.data import Dataset
from PIL import Image
import torchvision.transforms as transforms

class StanfordCarsDataset(Dataset):
  def __init__(self, root_dir, annos, transform=None):
    self.root_dir = root_dir
    self.annos = annos
    self.transform = transform
    
  def __len__(self):
    return len(self.annos)

  def __getitem__(self, idx):
    item = self.annos[idx]
    img_name = item[-1][0] # filename
    label = item[-2].squeeze().item() - 1 # class index começa em 1
    img_path = os.path.join(self.root_dir, img_name)
    image = Image.open(img_path).convert('RGB')
    
    if self.transform:
      image = self.transform(image)
      
    return image, label
  
# Iniciar dataset e loader
transform = transforms.Compose([
  transforms.Resize((224, 224)),
  transforms.ToTensor(),
  transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
]) 

train_dataset = StanfordCarsDataset(root_dir=os.path.join(base_path, 'cars_train', 'cars_train'),
                                    annos=train_annos,
                                    transform=transform)

from torch.utils.data import DataLoader

train_loader = DataLoader(train_dataset, batch_size=32, shuffle=True)

# Checar os dados
# import matplotlib.pyplot as plt

# img, label = train_dataset[0]
# print('Classe: ', label)
# plt.imshow(img.permute(1, 2, 0)) # Converte de [C, H, W] para [H, W, C]
# plt.show()

# Começando o fine tuning

from torchvision.models import resnet50, ResNet50_Weights
import torch.nn as nn

weights = ResNet50_Weights.DEFAULT
model = resnet50(weights=weights)
num_classes = len(classes_meta)
model.fc = nn.Linear(model.fc.in_features, num_classes)

# Treinar o modelo
import torch
import torch.optim as optim

device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
model = model.to(device)

criterion = nn.CrossEntropyLoss()
optimizer = optim.Adam(model.parameters(), lr=1e-4)

for epoch in range(10): # Número de épocas, pode aumentar depois
  model.train()
  running_loss = 0.0
  correct = 0
  total = 0
  
  for images, labels in train_loader:
    images, labels = images.to(device), labels.to(device)
    
    optimizer.zero_grad()
    outputs = model(images)
    loss = criterion(outputs, labels)
    loss.backward()
    optimizer.step()
    
    running_loss += loss.item()
    _, predicted = outputs.max(1)
    total += labels.size(0)
    correct += (predicted == labels).sum().item()
    
  print(f"Epoch {epoch+1} | Loss: {running_loss/len(train_loader):.4f} | Acc: {100 * correct / total:.2f}%")

# Salvar o modelo treinado
torch.save(model.state_dict(), 'modelo_carro_resnet50.pt')