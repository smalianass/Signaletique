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
const dynamicForm = document.getElementById('dynamic-form');
const copyJsonButton = document.getElementById('copy-json-button');

const keyLabelsFr = {
    manufacturer: "Fabricant",
    model: "Modèle",
    norm: "Norme(s)",
    serial_number: "Numéro de série",
    weight_kg: "Poids (kg)",
    standard: "Standard",
    type: "Type",
    ip_rating: "Indice de protection (IP)",
    insulation_class: "Classe d'isolation",
    ambient_temperature: "Température ambiante",
    configurations: "Configurations"
};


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
    jsonOutput.textContent = '';
    
    if (!jsonData || jsonData.length === 0) {
        jsonOutput.textContent = 'Aucune donnée JSON brute reçue.';
        return;
    }

    const internalJson = {};
    jsonData.forEach(item => {
        internalJson[item.key] = item.value;
    });

    const updateJsonOutput = () => {
        jsonOutput.textContent = JSON.stringify(internalJson, null, 2);
        Prism.highlightElement(jsonOutput);
    };

    addForm(jsonData);

    updateJsonOutput();
}

function addForm(jsonData)
{
    dynamicForm.innerHTML = '';

    jsonData.forEach(item => {
        const container = document.createElement('div');
        container.style.marginBottom = '1em';

        const label = document.createElement('label');
        label.textContent = (keyLabelsFr[item.key] || item.key);
        label.style.fontWeight = 'bold';
        container.appendChild(label);

        const value = item.value;

        if (Array.isArray(value)) {
            if (value.length > 0 && typeof value[0] === 'object' && !Array.isArray(value[0])) {
                value.forEach(
                    (obj, i) => {
                        const subContainer = document.createElement('div');
                        subContainer.style.padding = '8px';
                        subContainer.style.marginTop = '5px';

                        const subTitle = document.createElement('div');
                        subTitle.textContent = `Configuration ${i + 1}`;
                        subTitle.style.fontStyle = 'italic';
                        subContainer.appendChild(subTitle);

                        for (const subKey in obj) {
                            const input = document.createElement('input');
                            input.type = 'text';
                            input.value = obj[subKey];
                            input.placeholder = subKey;
                            input.style.display = 'block';
                            input.style.marginBottom = '4px';

                            input.addEventListener('input',
                                (e) => {
                                    internalJson[item.key][i][subKey] = e.target.value;
                                    updateJsonOutput();
                                }
                            );

                            subContainer.appendChild(input);
                        }

                        container.appendChild(subContainer);
                    }
                );
            } else {
                value.forEach(
                    (val, i) => {
                        const input = document.createElement('input');
                        input.type = 'text';
                        input.value = val;
                        input.style.display = 'block';

                        input.addEventListener('input',
                            (e) => {
                                internalJson[item.key][i] = e.target.value;
                                updateJsonOutput();
                            }
                        );

                        container.appendChild(input);
                    }
                );
            }
        
        } else {
            const input = document.createElement('input');
            input.type = 'text';
            input.value = value;
            input.style.display = 'block';

            input.addEventListener('input',
                (e) => {
                    internalJson[item.key] = e.target.value;
                    updateJsonOutput();
                }
            );

            container.appendChild(input);
        }

        dynamicForm.appendChild(container);
    });
}

// Appel la fonction uploadImage lors du clic sur le bouton
uploadButton.addEventListener('click', uploadImage);

copyJsonButton.addEventListener('click',
    () => {
        const button = document.getElementById('copy-json-button');
        const jsonText = document.getElementById('json-output').textContent;

        if (!jsonText) return;

        navigator.clipboard.writeText(jsonText)
            .then(() => {
                button.classList.add('copied');
                setTimeout(() => button.classList.remove('copied'), 1500);
            })
            .catch(err => {
                console.error('Erreur de copie :', err);
            });
    }
);