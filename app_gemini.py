import os

import chromadb
import fitz  # PyMuPDF
import streamlit as st
from dotenv import load_dotenv
from google.generativeai import GenerativeModel, configure
from sentence_transformers import SentenceTransformer

# Carrega as variáveis de ambiente do arquivo .env (se existir)
load_dotenv()

# Configuração inicial do Gemini
API_KEY = os.getenv("GOOGLE_API_KEY") # Obtém a chave da API de uma variável de ambiente

if not API_KEY:
    st.error("Erro: A chave da API do Google Gemini não foi configurada. Por favor, defina a variável de ambiente 'GOOGLE_API_KEY'.")
    st.stop() # Interrompe a execução do Streamlit se a chave da API não estiver presente

configure(api_key=API_KEY)

# Configuração da API do Gemini e Modelos
gen_model = GenerativeModel("gemini-1.5-pro-latest")
embedding_model = SentenceTransformer('all-MiniLM-L6-v2')

st.title("Chatbot PDF - Challenge DP-100 Microsoft - Google Gemini")

# Inicialização do cliente ChromaDB e da coleção
@st.cache_resource
def get_chroma_db():
    client = chromadb.PersistentClient(path="./chromadb_db")
    return client.get_or_create_collection(name="pdf_chunks")

collection = get_chroma_db()

uploaded_file = st.file_uploader("Envie seu arquivo PDF", type=["pdf"])

if uploaded_file:
    # 1. Extração de texto e criação de chunks
    with st.spinner('Processando PDF...'):
        doc = fitz.open(stream=uploaded_file.read(), filetype="pdf")
        text = ""
        for page in doc:
            text += page.get_text()

        # Adicionando uma verificação para garantir que o texto não está vazio
        if not text.strip():
            st.error("Não foi possível extrair texto do PDF. Por favor, tente outro arquivo.")
            st.stop()

        chunks = [text[i:i + 1000] for i in range(0, len(text), 1000)]
        st.write(f"Total de chunks: **{len(chunks)}**")
        
        # 2. Criação de embeddings e indexação
        st.info("Criando e indexando embeddings...")
        embeddings = embedding_model.encode(chunks)
        
        # Otimizando a adição de dados para processamento em lote
        collection.add(
            ids=[str(idx) for idx in range(len(embeddings))],
            embeddings=[e.tolist() for e in embeddings],
            metadatas=[{"text": chunks[idx]} for idx in range(len(chunks))]
        )
        st.success("Embeddings criados e indexados com sucesso!")

    st.markdown("---")
    st.write("Agora você pode fazer perguntas sobre o conteúdo do PDF.")

    question = st.text_input("Faça uma pergunta sobre o conteúdo do PDF")
    
    if question:
        st.info("Buscando por respostas...")
        # 3. Busca de informações e geração de resposta
        with st.spinner('Gerando resposta...'):
            question_embedding = embedding_model.encode([question])[0]
            
            results = collection.query(
                query_embeddings=[question_embedding.tolist()],
                n_results=1
            )
            
            # Verificação para evitar erros se a busca não retornar resultados
            if results['metadatas'] and results['metadatas'][0]:
                context = results['metadatas'][0][0]['text']
            else:
                context = "Nenhum conteúdo relevante encontrado no documento para esta pergunta."
            
            prompt = (
                "Você é um assistente que responde APENAS com base no trecho do PDF fornecido.\n\n"
                f"Contexto: {context}\n\n"
                f"Pergunta: {question}\n\n"
                "Resposta:"
            )

            try:
                response = gen_model.generate_content(
                    contents=prompt,
                    generation_config={
                        "temperature": 0.2,
                        "max_output_tokens": 256
                    }
                )
                
                # Verificação para evitar erros se a API não retornar candidatos
                if response.candidates:
                    answer = response.candidates[0].content.parts[0].text
                    st.write("## **Resposta:**")
                    st.success(answer)
                else:
                    st.error("Não foi possível gerar uma resposta. Tente reformular a pergunta.")
            except Exception as e:
                st.error(f"Ocorreu um erro ao gerar a resposta: {e}")