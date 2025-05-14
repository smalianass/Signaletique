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

### Exécuter l'Application

Une fois l'installation terminée, vous pouvez exécuter l'application Flask :

* **Démarrer l'API de Ovis**

    ```bash
    python -m uvicorn app_ovis:app --host 0.0.0.0 --port 8000
    ```

* **Démarrer l'API de InternVL**

    ```bash
    python -m uvicorn app_internvl:app --host 0.0.0.0 --port 8000
    ```