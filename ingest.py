import os
# On importe les outils nécessaires de LlamaIndex
from llama_index.core import VectorStoreIndex, SimpleDirectoryReader, Settings
from llama_index.embeddings.huggingface import HuggingFaceEmbedding

def main():
    print("Démarrage de l'ingestion...")

    # 1. configuration du modèle d'embedding
    print("Chargement du modèle d'embedding local...")
    Settings.embed_model = HuggingFaceEmbedding(
        model_name="BAAI/bge-small-en-v1.5"
    )

    # 2. lecture des documents la collecte
    # SimpleDirectoryReader scanne d/'data' et lire tout ce qu'il trouve 
    print("Lecture des fichiers dans /data...")
    documents = SimpleDirectoryReader("data").load_data()
    print(f"   -> {len(documents)} document(s) chargé(s).")

    # 3. indexation 
    # texte est transformé en vecteurs et organisé.
    print("Création de l'index vectoriel (vector store)...")
    index = VectorStoreIndex.from_documents(documents)

    # 4. sauvegarde 
    #On sauvegarde le résultat dans un dossier 'storage' pour pas
    # avoir à tout recalculer à chaque fois qu'on pose une question
    index.storage_context.persist(persist_dir="./storage")
    print("Terminé, L'index est sauvegardé dans le dossier 'storage'.")

if __name__ == "__main__":
    main()