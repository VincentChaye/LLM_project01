from llama_index.core import StorageContext, load_index_from_storage, Settings
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.llms.ollama import Ollama

def main():
    # 1. configuration des modèles
    # On rappelle qu'on utilise le modèle d'embedding local (le même que ingestion)avantage de se modele c'est qu'il fait que quelques Mo	
    Settings.embed_model = HuggingFaceEmbedding(model_name="BAAI/bge-small-en-v1.5")
    
    # On configure le LLM : on dit à LlamaIndex d'utiliser Ollama avec le modèle "mistral"
    Settings.llm = Ollama(model="mistral", request_timeout=300.0)

    # 2. chargement de index
    print("Chargement de la base de connaissances...")
    storage_context = StorageContext.from_defaults(persist_dir="./storage")
    index = load_index_from_storage(storage_context)

    # 3. création du moteur de recherche
    # Le "query_engine" est l'objet qui fait le lien entre la question et les docs
    query_engine = index.as_query_engine()

    # 4. interaction
    print("\nPose ta question sur les documents (ou 'q' pour quitter) :")
    
    while True:
        question = input("\nTa question : ")
        if question.lower() == 'q':
            break
            
        print("Réflexion en cours...")
        response = query_engine.query(question)
        
        print("\nRéponse :")
        print(response)
        print("-" * 30)

if __name__ == "__main__":
    main()