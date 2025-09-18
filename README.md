# 🤖 Chatbot PDF RAG - Microsoft Challenge DP-100

## 📋 Visão Geral do Projeto

Este é um sistema de **RAG (Retrieval-Augmented Generation)** que permite fazer perguntas sobre o conteúdo de documentos PDF usando a inteligência artificial generativa. O projeto foi desenvolvido como parte do **Microsoft Certification Challenge DP-100** na plataforma DIO, demonstrando domínio em IA e embeddings vetoriais.

## 🚀 Tecnologias Utilizadas

  * **Python 3.9+**: Linguagem de programação principal.
  * **Streamlit**: Framework utilizado para a interface web interativa e moderna.
  * **Google Gemini**: Modelo de IA generativa responsável por criar as respostas contextuais e naturais.
  * **ChromaDB**: Base de dados vetorial para a busca semântica por similaridade.
  * **Sentence Transformers**: Biblioteca para a geração eficiente de embeddings.
  * **PyMuPDF**: Ferramenta para extração e processamento robusto de documentos PDF.

-----

## 🏗️ Arquitetura RAG

O fluxo de trabalho do sistema segue uma arquitetura de Geração Aumentada por Recuperação:

`PDF → Extração → Chunking → Embeddings → Indexação → Busca Semântica → Resposta da IA`

## ✨ Funcionalidades

  * **Upload Inteligente de PDFs**: Permite o envio e o processamento de documentos PDF de forma eficiente.
  * **Interface Web Moderna**: Oferece uma experiência de usuário intuitiva e responsiva.
  * **Extração Robusta de Texto**: Garante a extração de texto completa com validações para evitar erros.
  * **Busca Semântica**: Encontra os trechos mais relevantes do documento com base na sua pergunta.
  * **Respostas Contextuais**: Gera respostas precisas e com base no conteúdo do PDF.
  * **Otimização de Performance**: Utiliza cache para garantir um desempenho rápido.
  * **Tratamento de Erros**: Inclui um tratamento de erros abrangente para uma experiência mais fluida.

-----

## 🔧 Como Executar o Projeto

1.  **Clone o repositório:**

    ```bash
    git clone https://github.com/everton754/chatbot-pdf-final.git
    cd chatbot-pdf-final
    ```

2.  **Crie e ative o ambiente virtual:**

    ```bash
    python -m venv venv
    # No Windows:
    venv\Scripts\activate
    # No Mac/Linux:
    source venv/bin/activate
    ```

3.  **Instale as dependências:**

    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure sua API Key:**
    Crie um arquivo chamado `.env` na raiz do projeto e adicione sua chave de API do Google Gemini.

    ```
    GOOGLE_API_KEY="sua_chave_aqui"
    ```

5.  **Execute o aplicativo:**

    ```bash
    streamlit run app_gemini.py
    ```

Essa versão aprimorada mantém a sua organização, mas usa o Markdown para criar subtítulos, listas e blocos de código mais claros, tornando a leitura mais agradável e profissional.
