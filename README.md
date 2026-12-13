# 🚗 Identificador de Carros

Sistema de **classificação automática de modelos de carros** a partir de imagens, usando aprendizado profundo. Uma **ResNet50** pré-treinada foi ajustada (fine-tuning) com **PyTorch** no Stanford Cars Dataset e é servida em uma interface **Streamlit**. O repositório também traz um **crawler** para coletar imagens de carros populares no Brasil e expandir o dataset.

## 📸 Demonstração

![Interface do identificador de carros](image/README/1752863120993.png)

## 🧠 Sobre o Projeto

O objetivo é construir um identificador visual de carros com base em imagens reais. O modelo classifica marca, modelo e ano do veículo usando uma rede convolucional pré-treinada (ResNet50) adaptada para o problema. A base de treino é o [Stanford Cars Dataset](https://www.kaggle.com/datasets/eduardo4jesus/stanford-cars-dataset); o crawler (`crawler.py`) coleta imagens de carros populares no Brasil para ampliar a base.

## 🚀 Funcionalidades

### 🌐 Interface via Streamlit (`app.py`)

- Upload de imagens `.jpg`, `.jpeg` ou `.png`;
- Exibe a classe prevista pelo modelo (marca + modelo + ano);
- Mostra a confiança da previsão (probabilidade softmax).

### 🧠 Modelo (`model_training.py`)

- Modelo base: `resnet50` do **torchvision** com pesos do ImageNet (`ResNet50_Weights.DEFAULT`) e a camada final (`fc`) substituída para **196 classes**.
- Imagens redimensionadas para 224×224 e normalizadas com a média/desvio padrão do ImageNet.
- Treino com `CrossEntropyLoss`, otimizador Adam (`lr=1e-4`), batch de 32 e 10 épocas; a loss e a acurácia de treino de cada época são exibidas no terminal.
- O modelo treinado é salvo em `modelo_carro_resnet50.pt` (versionado com **Git LFS**, ~96 MB).
- A acurácia final não está registrada no repositório.

### 🚘 Classes suportadas

O modelo reconhece as **196 classes do Stanford Cars Dataset** (marca, modelo, carroceria e ano, por exemplo `Acura TL Sedan 2012`, `FIAT 500 Abarth 2012`, `Volkswagen Golf Hatchback 1991`). A lista completa está em [`car_classes.txt`](car_classes.txt), gerada a partir dos metadados do dataset por `generate_class_names.py`.

### 🕷️ Crawler de carros brasileiros (`crawler.py`)

- Usa o `GoogleImageCrawler` do `icrawler` para baixar imagens de frente, traseira e lateral de cada modelo/ano (45 imagens por padrão, mínimo de 200×200 px).
- Salva em `dataset/brasileiros/<modelo> <ano>/`.
- Já inclui chamadas (comentadas) para modelos como Onix, HB20, Corsa, Palio, Corolla, Civic, Fit e HR-V.

## 🛠️ Tecnologias Utilizadas

| Tecnologia                                      | Descrição                                                    |
| ----------------------------------------------- | ------------------------------------------------------------ |
| [PyTorch](https://pytorch.org/)                 | Treinamento e ajuste fino do modelo ResNet50                 |
| [Torchvision](https://pytorch.org/vision/)      | Acesso a modelos pré-treinados e transformações para imagens |
| [Streamlit](https://streamlit.io/)              | Interface web interativa                                     |
| [icrawler](https://github.com/hellock/icrawler) | Web scraping automatizado de imagens de carros brasileiros   |
| [Kaggle API](https://github.com/Kaggle/kaggle-api) | Download do dataset via terminal                          |
| [SciPy](https://scipy.org/)                     | Leitura das anotações `.mat` do Stanford Cars                |
| [Pillow](https://python-pillow.org)             | Manipulação de imagens                                       |
| [Matplotlib](https://matplotlib.org/)           | Visualização de amostras                                     |

## 📋 Requisitos

- Python 3.10 ou superior (exigido pelas versões atuais do PyTorch; `requirements.txt` não fixa versões)
- pip
- [Git LFS](https://git-lfs.com/) — necessário para baixar o arquivo do modelo (`modelo_carro_resnet50.pt`)
- Para treinar: o Stanford Cars Dataset e, de preferência, uma GPU com CUDA (o script usa a CPU se não houver GPU)

## ⚙️ Como Executar Localmente

> ⚠️ **Instale o Git LFS antes de clonar.** Sem ele, `modelo_carro_resnet50.pt` vem apenas como um arquivo-ponteiro de texto e o app falha ao carregar o modelo.

```bash
# Habilite o Git LFS (uma vez por máquina)
git lfs install

# Clone o repositório
git clone https://github.com/skti-dev/identificacao-de-carros.git
cd identificacao-de-carros

# Se você clonou antes de instalar o Git LFS, baixe o modelo com:
# git lfs pull

# Crie e ative o ambiente virtual
python -m venv .venv
source .venv/bin/activate  # Linux/macOS
.venv\Scripts\activate     # Windows

# Instale as dependências
pip install -r requirements.txt
```

### ▶️ Rodar a aplicação

```bash
streamlit run app.py
```

Acesse `http://localhost:8501`, envie a foto de um carro e veja o modelo identificado.

## 🏋️ Treinar o modelo (opcional)

### 📦 Download do Dataset

```bash
# Baixe o dataset do Kaggle (requer credenciais da API do Kaggle)
kaggle datasets download -d eduardo4jesus/stanford-cars-dataset
unzip stanford-cars-dataset.zip -d dataset/stanford-cars/
```

O `model_training.py` espera a seguinte estrutura:

```
dataset/stanford-cars/
├── car_devkit/devkit/cars_train_annos.mat
├── car_devkit/devkit/cars_meta.mat
└── cars_train/cars_train/   # imagens de treino
```

### 🧪 Treinar e gerar as classes

```bash
# Treina a ResNet50 e sobrescreve modelo_carro_resnet50.pt
python model_training.py

# (Re)gera car_classes.txt a partir de cars_meta.mat
python generate_class_names.py
```

### 🕷️ Rodar o crawler

```bash
# Baixa imagens para dataset/brasileiros/ (edite as chamadas de download_images no final do arquivo)
python crawler.py
```

## 🔐 Variáveis de Ambiente

O app e os scripts do projeto não leem variáveis de ambiente. Apenas o download do dataset pela CLI do Kaggle precisa de credenciais, fornecidas pelo arquivo `~/.kaggle/kaggle.json` ou pelas variáveis abaixo:

| Variável          | Obrigatória                      | Descrição                       |
| ----------------- | -------------------------------- | ------------------------------- |
| `KAGGLE_USERNAME` | Só para baixar o dataset         | Seu usuário do Kaggle.          |
| `KAGGLE_KEY`      | Só para baixar o dataset         | Chave da API do Kaggle.         |

## 💡 Próximos Passos

- [ ] Incluir as imagens de carros brasileiros coletadas pelo crawler no treinamento
- [ ] Implementar dashboard de métricas por classe
- [ ] Treinamento incremental com imagens enviadas por usuários

## 🙏 Créditos do Dataset

- **Stanford Cars Dataset** — Jonathan Krause, Michael Stark, Jia Deng e Li Fei-Fei. *3D Object Representations for Fine-Grained Categorization*, 4th IEEE Workshop on 3D Representation and Recognition (3dRR-13), 2013. Espelho usado: [eduardo4jesus/stanford-cars-dataset](https://www.kaggle.com/datasets/eduardo4jesus/stanford-cars-dataset) no Kaggle.
- **Imagens de carros brasileiros** — coletadas da busca de imagens do Google com o `crawler.py`; os direitos pertencem aos respectivos autores.

> O dataset e as imagens coletadas **não** são cobertos pela licença deste repositório e possuem termos de uso próprios (o Stanford Cars é disponibilizado para fins de pesquisa não comercial). Consulte as fontes originais antes de reutilizá-los.

## 📄 Licença

O código deste projeto é distribuído sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

## 📬 Contato

Criado por **Augusto Seabra** — [LinkedIn](https://linkedin.com/in/augusto-seabra-desenvolvedor)
