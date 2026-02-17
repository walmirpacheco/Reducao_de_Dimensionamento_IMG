# Redução de Dimensionalidade em Imagens

![Python](https://img.shields.io/badge/Python-3.6+-blue.svg)
![Licença](https://img.shields.io/badge/Licença-MIT-green.svg)
![Sem Bibliotecas](https://img.shields.io/badge/Sem%20Bibliotecas-Externas-orange.svg)

## 📋 Descrição do Projeto

Este projeto implementa um sistema completo de **redução de dimensionalidade em imagens** através da manipulação de cores, utilizando **apenas Python puro**, sem dependências de bibliotecas externas como OpenCV, PIL ou NumPy.

O processamento é feito em duas etapas principais:
1. **RGB → Escala de Cinza**: Redução de 3 canais para 1 canal (24 bits → 8 bits)
2. **Escala de Cinza → Binário**: Redução de 8 bits para 1 bit (preto e branco)

## 🎯 Objetivo

Demonstrar como a redução de dimensionalidade afeta a percepção visual e o tamanho dos dados de uma imagem, implementando todo o processamento de forma didática e sem dependências externas.

## 🚀 Funcionalidades

- ✅ **Leitura de PNG nativa** - Processa arquivos PNG sem bibliotecas externas
- ✅ **Redução de dimensionalidade** - RGB → Cinza → Binário
- ✅ **Visualização gráfica** - Interface com Tkinter para mostrar as imagens
- ✅ **Visualização ASCII** - Alternativa para terminais sem interface gráfica
- ✅ **Exportação PPM** - Salva as imagens processadas em formato PPM
- ✅ **Análise quantitativa** - Estatísticas de redução de bits e cores
- ✅ **Imagem de teste** - Gera automaticamente uma simulação da Lenna se o arquivo não for encontrado

## 📊 Redução de Dimensionalidade

| Estágio | Canais | Bits/Pixel | Redução |
|---------|--------|------------|---------|
| Original (RGB) | 3 | 24 | - |
| Escala de Cinza | 1 | 8 | 66.7% |
| Binário | 1 | 1 | 95.8% |

## 🛠️ Como Usar

### Pré-requisitos
- Python 3.6 ou superior
- Tkinter (já incluso na instalação padrão do Python)