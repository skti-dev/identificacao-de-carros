# 🚗 Identificador de Carros

Um sistema de **classificação automática de modelos de carros** a partir de imagens, utilizando aprendizado profundo e um dataset misto com veículos internacionais e brasileiros. O projeto foi desenvolvido com **PyTorch** , **ResNet50** , **Streamlit** e expansão do dataset via **crawler** .

## 🧠 Sobre o Projeto

O objetivo do projeto é construir um identificador visual de carros com base em imagens reais. Ele classifica o modelo e a marca do veículo usando uma rede convolucional pré-treinada (ResNet50) adaptada para o problema. A base utilizada é o [Stanford Cars Dataset](https://www.kaggle.com/datasets/eduardo4jesus/stanford-cars-dataset), complementada com imagens de carros populares no Brasil, coletadas com web scraping automatizado.

## 📸 Demonstração

`<img width="779" height="908" alt="image" src="https://github.com/user-attachments/assets/5d505d0a-1bf0-4c90-804b-49e81c89a8af" />`

## 🚀 Destaques Técnicos

### 🔎 Dataset Estendido

- Utiliza o _Stanford Cars Dataset_ , com mais de **16 mil imagens** de 196 categorias de carros.
- Adiciona exemplos de **carros brasileiros populares** (como Gol, Uno, Onix e HB20) usando um crawler com a biblioteca `icrawler`.

### 🧠 Arquitetura do Modelo

- Modelo base: `resnet50` do **torchvision** , com os **últimos layers ajustados para classificação multiclasse** .
- Treinamento com **PyTorch** , validação e métricas com **scikit-learn** e `matplotlib`.
- Otimização com técnicas como **data augmentation** , **early stopping** e **normalização** padrão de imagens.

### 🌐 Interface via Streamlit

- Interface web simples e funcional para:
  - Fazer upload de imagens;
  - Exibir previsão do modelo (marca + modelo);
  - Mostrar acurácia geral do classificador;

## 🛠️ Tecnologias Utilizadas

| Tecnologia                                      | Descrição                                                    |
| ----------------------------------------------- | ------------------------------------------------------------ |
| [PyTorch](https://pytorch.org/)                 | Treinamento e ajuste fino do modelo ResNet50                 |
| [Torchvision](https://pytorch.org/)             | Acesso a modelos pré-treinados e transformações para imagens |
| [Streamlit](https://streamlit.io/)              | Interface web interativa                                     |
| [icrawler](https://github.com/hellock/icrawler) | Web scraping automatizado de imagens de carros brasileiros   |
| [Kaggle API]()                                  | Download do dataset via terminal                             |
| [Pillow](https://python-pillow.org)             | Manipulação de imagens                                       |
| [Matplotlib](https://matplotlib.org/)           | Visualização de métricas e amostras                          |

⚙️ Como Executar Localmente

```
# Clone o repositório
git clone https://github.com/seu-usuario/identificador-carros.git
cd identificador-carros

# Crie e ative o ambiente virtual
python -m venv .venv
source .venv/bin/activate  # Linux/macOS
.venv\Scripts\activate     # Windows

# Instale as dependências
pip install -r requirements.txt
```

## 📦 Download do Dataset

```
# Baixe o dataset do Kaggle
kaggle datasets download -d eduardo4jesus/stanford-cars-dataset
unzip stanford-cars-dataset.zip -d data/
```

## 🕷️ Rodar o crawler (opcional)

```
# Executa o crawler para coletar mais imagens
python scripts/crawler_brasileiro.py
```

## ▶️ Rodar a aplicação

```
# Iniciar interface Streamlit
streamlit run app.py
```

## 💡 Próximos Passos

- [ ] Melhorar performance em veículos nacionais com poucas amostras
- [ ] Implementar dashboard de métricas por classe
- [ ] Treinamento incremental com imagens enviadas por usuários

## 📬 Contato

Criado por **Augusto Seabra** — [LinkedIn](https://linkedin.com/in/augusto-seabra-desenvolvedor)
