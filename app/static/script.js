const dropZone = document.getElementById('drop-zone');
const imageInput = document.getElementById('image-input');
const fileListDisplay = document.getElementById('file-list');
const uploadButton = document.getElementById('upload-button');
const resultDiv = document.getElementById('result');
const analyseContainer = document.getElementById('analyse-container');
const jsonOutput = document.getElementById('json-output');
const modelSelect = document.getElementById('model');
const fullscreenOverlay = document.getElementById('image-fullscreen-overlay');
const fullscreenImage = document.getElementById('fullscreen-image');
const imagePreviewContainer = document.createElement('div');
imagePreviewContainer.id = 'image-preview-container';
imagePreviewContainer.style.marginTop = '15px';
document.body.insertBefore(imagePreviewContainer, document.getElementById('model').parentNode);

function handleFiles(files)
{
    imagePreviewContainer.innerHTML = '';
    fileListDisplay.innerHTML = '';

    if (files.length > 0) {
        const file = files[0];

        if (file.type.startsWith('image/')) {
            const reader = new FileReader();

            reader.onload = function(e) {
                const img = document.createElement('img');
                img.src = e.target.result;
                img.style.maxWidth = '150px';
                img.style.height = 'auto';
                img.style.cursor = 'pointer'; // Indiquer que l'image est cliquable

                // Ajouter un écouteur d'événements pour afficher l'image en plein écran
                img.addEventListener('click', function() {
                    fullscreenImage.src = this.src; // Définir la source de l'image plein écran
                    fullscreenOverlay.style.display = 'flex'; // Afficher la superposition
                });

            imagePreviewContainer.appendChild(img); // Ajouter l'image au conteneur de prévisualisation

            // Afficher également le nom du fichier (facultatif)
            const p = document.createElement('p');
            p.textContent = file.name;
            fileListDisplay.appendChild(p);
        }

        // Lire le contenu du fichier comme une URL de données (base64)
        reader.readAsDataURL(file);
    } else {
        const p = document.createElement('p');
        p.classList.add('error-message');
        p.innerHTML = `Fichier non supporté : ${file.name}<br>Veuillez choisir une image`;
        fileListDisplay.appendChild(p);
        imageInput.value = '';
        }
    }
}

// Cache l'image en plein écran lors du clic sur la superposition
fullscreenOverlay.addEventListener('click',
    function() {
        this.style.display = 'none';
    }
);

// Gestion du clic sur la zone de glisser-déposer pour ouvrir le sélecteur de fichiers
dropZone.addEventListener('click',
    () => {
        imageInput.click();
    }
);

// Gestion du survol de la zone de glisser-déposer
dropZone.addEventListener('dragover',
    (e) => {
        e.preventDefault();
        dropZone.classList.add('dragover');
    }
);

// Gestion de la sortie de la souris de la zone de glisser-déposer
dropZone.addEventListener('dragleave',
    (e) => {
        e.preventDefault();
        dropZone.classList.remove('dragover');
    }
);

// Gestion du dépôt de fichiers dans la zone
dropZone.addEventListener('drop',
    (e) => {
        e.preventDefault();
        dropZone.classList.remove('dragover');
        const files = e.dataTransfer.files;
        if (files.length > 0) {
        handleFiles(files);
        imageInput.files = files;
        } else {
        fileListDisplay.innerHTML = '';
        }
    }
);

// Gestion du changement de sélection de fichier via l'input
imageInput.addEventListener('change',
    function()
    {
        handleFiles(this.files);
    }
);

// Gestion du clic sur le logo pour recharger la page
document.getElementById('logo').addEventListener('click', function() {
    window.location.reload();
    if (imageInput) {
        imageInput.value = ''; // Réinitialise la valeur de l'input file
      }
});

// Fonction asynchrone pour télécharger l'image et analyser le résultat
async function uploadImage()
{
    const file = imageInput.files[0];
    const selectedModel = modelSelect.value;

    if (!file) {
        resultDiv.innerText = 'Veuillez sélectionner un fichier image.';
        analyseContainer.style.display = 'none';
        return;
    }

    const formData = new FormData();
    formData.append('image', file);
    formData.append('model', selectedModel);

    try {
        resultDiv.innerText = 'Téléchargement et analyse en cours...';
        analyseContainer.style.display = 'none';

        const response = await fetch('/upload',
            {
                method: 'POST',
                body: formData
            }
        );

        if (response.ok) {
            const data = await response.json();
            resultDiv.innerText = data.message || 'Analyse réussie !';
            analyseContainer.style.display = 'block';
            displayJsonResponse(data.json_output);
        } else {
            const errorData = await response.json();
            resultDiv.innerText = `Erreur lors du traitement: ${errorData.error || response.statusText}`;
            analyseContainer.style.display = 'block';
            jsonOutput.textContent = 'Erreur lors de la récupération des données.';
        }
    } catch (error) {
        resultDiv.innerText = `Une erreur s'est produite: ${error.message}`;
        analyseContainer.style.display = 'block';
        jsonOutput.textContent = 'Erreur de connexion.';
    }
}

// Fonction pour afficher proprement la réponse JSON
function displayJsonResponse(jsonData)
{
    if (jsonData && jsonData.length == 0) {
        jsonOutput.textContent = 'Aucune donnée JSON brute reçue.';
        return;
    }
        console.log("Données JSON à afficher :", jsonData);
    if (jsonData && Array.isArray(jsonData)) {
        const jsonObject = {};
        jsonData.forEach(item => {
        jsonObject[item.key] = item.value;
        });
        jsonOutput.textContent = JSON.stringify(jsonObject, null, 2);
    } else if (jsonData) {
        jsonOutput.textContent = JSON.stringify(jsonData, null, 2);
    } else {
        jsonOutput.textContent = 'Aucune donnée JSON brute reçue.';
    }
    Prism.highlightElement(jsonOutput);
}

// Appel la fonction uploadImage lors du clic sur le bouton
uploadButton.addEventListener('click', uploadImage);