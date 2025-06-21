import streamlit as st
from PIL import Image
import torch
import torchvision.transforms as transforms
import torchvision.models as models
import torch.nn.functional as F

st.set_page_config(page_title="Identificador de carros", page_icon="🚗", layout="centered")

with open('car_classes.txt', 'r') as f:
  class_names = [line.strip() for line in f.readlines()]
  
@st.cache_resource
def load_model():
  model = models.resnet50(pretrained=True)
  model.fc = torch.nn.Linear(model.fc.in_features, len(class_names))
  model.load_state_dict(torch.load('modelo_carro_resnet50.pt', map_location=torch.device('cpu')))
  model.eval()
  return model

model = load_model()

transform = transforms.Compose([
  transforms.Resize((224, 224)),
  transforms.ToTensor(),
  transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
])

st.title('Identificador de modelo de carro 🚗')
st.write('Faça o upload de uma imagem de um carro e descubra qual o é o modelo!')

uploaded_file = st.file_uploader('📸 Envie uma imagem do carro', type=['jpg', 'jpeg', 'png'])

if uploaded_file is not None:
  image = Image.open(uploaded_file).convert('RGB')
  st.image(image, caption='Imagem enviada', use_container_width=True)
  
  with st.spinner('Identificando o modelo do carro..'):
    img_tensor = transform(image).unsqueeze(0) # [1, 3, 224, 224]
    with torch.no_grad():
      outputs = model(img_tensor)
      probs = F.softmax(outputs, dim=1)
      confidence, pred = torch.max(probs, 1)
      predicted_class = class_names[pred.item()]
      confidence_score = confidence.item()
  
  st.success(f"✅ Modelo identificado: **{predicted_class}**\n\n🔢 Confiança: **{confidence_score * 100:.2f}%**")

