# Projet : Analyse de plaques signlalétiques

## Guide d'Installation
### Prérequis

Avant de commencer, assurez-vous d'avoir les éléments suivants installés :

* **Python 3.9+**
* **pip**

### Étapes d'Installation

1.  **Créer un environnement virtuel** :
    ```bash
    python -m venv .venv
    # ou
    python3 -m venv .venv
    ```

2.  **Activer l'environnement virtuel** :
    * **Sous Linux/macOS** :
        ```bash
        source .venv/bin/activate
        ```
    * **Sous Windows avec l'Invite de commandes** :
        ```bash
        .venv\Scripts\activate
        ```
    * **Sous Windows avec PowerShell** :
        ```powershell
        .\.venv\Scripts\Activate.ps1
        ```

2.  **Installer les dépendances** :
    ```bash
    pip install -r requirements.txt
    # ou
    pip3 install -r requirements.txt
    ```

3.  **Configurer les variables d'environnement** :

    Compléter le fichier .env :

    ```
    OPENAI_API_KEY=VOTRE_CLE_API
    GEMINI_API_KEY=VOTRE_CLE_API
    OVIS_API_URL=http://localhost:8000/api/ovis/predict
    INTERNVL_API_URL=http://localhost:8000/api/internvl/predict
    ```

    `OVIS_API_URL` et `INTERNVL_API_URL` correspondent aux URLs actuelles sur lesquelles sont exposées les modèles locaux.
    Pour que ces modèles fonctionnes, leur scripts python doivent être lancés pouvoir être utilisés.
    Pour cela, veuillez lire le README de modèle.

    #### Obtenir une clé API OpenAI

    1.  **Accéder au site d'OpenAI Developer :** Rendez-vous sur le site [https://platform.openai.com/api-keys](https://platform.openai.com/api-keys) et créez un compte ou connectez-vous si vous en avez déjà un.
    2.  **Créer une nouvelle clé secrète :** Cliquez sur le bouton "Create new secret key".
    Une fenêtre apparaîtra affichant votre nouvelle clé API. **Il faut la copier et la stocker immédiatement**, car vous ne pourrez plus la voir ensuite : il faudra alors en récréer une nouvelle si elle est perdue.

    #### Obtenir une clé API Gemini

    1.  **Accéder à Google AI Studio :** Rendez-vous sur le site [https://makersuite.google.com/app/apikey](https://makersuite.google.com/app/apikey) et connectez-vous avec votre compte Google.
    2.  **Créer une nouvelle clé API :** Cliquez sur "Créer une clé API".


### Exécuter l'Application

Une fois l'installation terminée, vous pouvez exécuter l'application Flask :

1.  **Exécuter la commande Flask** :
    ```bash
    flask run
    # ou
    python ./app.py
    # ou
    python3 ./app.py
    ```

2.  **Accéder à l'application** : Une fois l'application démarrée, vous devriez voir une sortie dans votre terminal indiquant l'adresse sur laquelle l'application est en cours d'exécution (généralement [http://127.0.0.1:5000/](http://127.0.0.1:5000/)). Entrez cette adresse dans votre navigateur web pour accéder à l'application.