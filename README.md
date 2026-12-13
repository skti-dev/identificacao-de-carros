# Identificador de carros

Classifica marca, modelo e ano de um carro a partir de uma foto, com uma ResNet50 servida em uma interface Streamlit.

![Python 3.10+](https://img.shields.io/badge/Python-3.10+-3776ab?logo=python&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-ResNet50-ee4c2c?logo=pytorch&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-interface-ff4b4b?logo=streamlit&logoColor=white)
[![Licença MIT](https://img.shields.io/badge/licen%C3%A7a-MIT-blue)](LICENSE)

![Foto de um sedã identificada como Hyundai Elantra Sedan 2007, com a confiança da previsão](docs/images/interface.png)

[Ver outros projetos no hub](https://skti-dev.github.io/portfolio-vue-3/)

## Sobre

Experimento de visão computacional: ajuste fino de uma ResNet50 no Stanford Cars Dataset. Roda na sua máquina, sem conta nem chave de API; o modelo treinado vem no repositório por Git LFS.

| Facilidade de uso | Status |
|---|---|
| Roda com uma chave | Experimento |

## Funcionalidades

- Upload de fotos `.jpg`, `.jpeg` ou `.png`.
- Mostra a classe prevista (marca, modelo, carroceria e ano) e a confiança.
- Reconhece as 196 classes do Stanford Cars, listadas em [`car_classes.txt`](car_classes.txt).
- Script de treino (`model_training.py`) e de geração da lista de classes.
- Crawler para baixar imagens de carros populares no Brasil; elas ainda não entram no treino.

A acurácia do modelo não está registrada no repositório.

## Como usar

### Rodar localmente

Requisitos: [Python](https://www.python.org/) 3.10 ou mais novo, pip e [Git LFS](https://git-lfs.com/).

> **Instale o Git LFS antes de clonar.** Sem ele, `modelo_carro_resnet50.pt` vem só como um arquivo-ponteiro e o app falha ao carregar o modelo.

```bash
git lfs install   # uma vez por máquina
git clone https://github.com/skti-dev/identificacao-de-carros.git
cd identificacao-de-carros
python -m venv .venv
source .venv/bin/activate   # no Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

Abra http://localhost:8501 e envie a foto de um carro. Se você clonou antes de instalar o Git LFS, rode `git lfs pull`.

| Comando | O que faz |
|---|---|
| `streamlit run app.py` | Inicia a interface |
| `python model_training.py` | Treina a ResNet50 e sobrescreve o modelo |
| `python generate_class_names.py` | Gera `car_classes.txt` a partir dos metadados do dataset |
| `python crawler.py` | Baixa imagens para `dataset/brasileiros/` |

### Treinar o modelo (opcional)

O treino usa GPU com CUDA se houver. Baixe o dataset (requer credenciais da API do Kaggle):

```bash
kaggle datasets download -d eduardo4jesus/stanford-cars-dataset
unzip stanford-cars-dataset.zip -d dataset/stanford-cars/
```

Estrutura esperada por `model_training.py`:

```
dataset/stanford-cars/
├── car_devkit/devkit/cars_train_annos.mat
├── car_devkit/devkit/cars_meta.mat
└── cars_train/cars_train/   # imagens de treino
```

## Configuração

Não há variáveis de ambiente no app nem nos scripts. Só o download do dataset pela CLI do Kaggle precisa de credenciais, em `~/.kaggle/kaggle.json` ou nas variáveis abaixo.

| Variável | Obrigatória | Para que serve |
|---|---|---|
| `KAGGLE_USERNAME` | Só para baixar o dataset | Usuário do Kaggle |
| `KAGGLE_KEY` | Só para baixar o dataset | Chave da API do Kaggle |

## Stack

- [PyTorch](https://pytorch.org/) e torchvision
- [Streamlit](https://streamlit.io/)
- SciPy (anotações `.mat`), Pillow e Matplotlib
- [icrawler](https://github.com/hellock/icrawler)

## Estrutura

```
app.py                     # interface Streamlit
model_training.py          # treino da ResNet50
generate_class_names.py    # lista de classes
car_classes.txt            # 196 classes
crawler.py                 # coleta de imagens
modelo_carro_resnet50.pt   # modelo treinado (Git LFS)
```

## Créditos e avisos

- **Stanford Cars Dataset**: Jonathan Krause, Michael Stark, Jia Deng e Li Fei-Fei, *3D Object Representations for Fine-Grained Categorization*, 4th IEEE Workshop on 3D Representation and Recognition (3dRR-13), 2013. Espelho usado: [eduardo4jesus/stanford-cars-dataset](https://www.kaggle.com/datasets/eduardo4jesus/stanford-cars-dataset) no Kaggle.
- **Imagens de carros brasileiros**: coletadas da busca de imagens do Google com `crawler.py`; os direitos são dos respectivos autores.
- O dataset e as imagens coletadas têm termos de uso próprios (o Stanford Cars é disponibilizado para pesquisa não comercial). Consulte as fontes antes de reutilizar.

## Licença

Código sob a licença MIT. Veja [`LICENSE`](LICENSE). O dataset e as imagens de terceiros não são cobertos por essa licença.

---

Feito por [Augusto Seabra](https://github.com/skti-dev) · parte do [hub de projetos](https://skti-dev.github.io/portfolio-vue-3/)
