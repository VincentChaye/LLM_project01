# 🤖 Local RAG Chatbot - RH Assistant

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![LlamaIndex](https://img.shields.io/badge/Framework-LlamaIndex-green)
![Ollama](https://img.shields.io/badge/LLM-Mistral%20(Ollama)-orange)
![Privacy](https://img.shields.io/badge/Privacy-100%25%20Offline-red)

Ce projet est une application de **RAG (Retrieval-Augmented Generation)** conçue pour interroger des documents d'entreprise (PDF, TXT) en langage naturel. 

Il utilise une architecture **100% locale** pour garantir la confidentialité des données : aucune donnée ne transite vers des API publiques (OpenAI, Google, etc.).

## 🏗 Architecture Technique

Le pipeline se divise en deux étapes :

1. **Ingestion :**
	* **Parsing :** `SimpleDirectoryReader` (LlamaIndex)
	* **Embeddings :** `BAAI/bge-small-en-v1.5` (via HuggingFace). Modèle haute performance pour la vectorisation sémantique.
	* **Stockage :** Index vectoriel local persistant.

2. **Inférence :**
	* **LLM :** Mistral 7B tournant sur **Ollama**.
	* **Orchestration :** LlamaIndex connecte la question utilisateur, recherche les chunks pertinents et génère la réponse via Mistral.

## 🚀 Prérequis

* **Python 3.10+** installé.
* **[Ollama](https://ollama.com/)** installé et en cours d'exécution.
* Un ordinateur avec au moins 8Go de RAM (16Go recommandé).

## 🛠️ Installation

1. **Cloner le dépôt :**
	```bash
	git clone https://github.com/votre-user/chatbot-rh.git
	cd chatbot-rh
	```

2. **Créer un environnement virtuel :**
	* *Windows :*
	  ```powershell
	  python -m venv venv
	  .\venv\Scripts\activate
	  ```
	* *Mac/Linux :*
	  ```bash
	  python3 -m venv venv
	  source venv/bin/activate
	  ```

3. **Installer les dépendances :**
	```bash
	pip install llama-index llama-index-embeddings-huggingface llama-index-llms-ollama llama-index-vector-stores-qdrant
	```

4. **Télécharger le modèle LLM :**
	```bash
	ollama pull mistral
	```

## 📖 Utilisation

### 1. Ingestion des documents

Placez vos fichiers (PDF, TXT) dans le dossier `data/`.
Lancez le script d'indexation :

```bash
python ingest.py
```

✅ Un dossier `storage/` est créé. Votre IA a "lu" les documents.

### 2. Discuter avec vos documents

Lancez l'interface de chat :

```bash
python query.py
```

Exemple d'interaction :

```
💬 Pose ta question sur les documents (ou 'q' pour quitter) :
> Quels sont les horaires de travail ?

🤔 Réflexion en cours...

🤖 Réponse :
Selon l'article 1 du règlement intérieur, les horaires sont de 9h00 à 18h00
```