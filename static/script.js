document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('prediction-form');
    const formSection = document.getElementById('form-section');
    const resultsSection = document.getElementById('results-section');
    const resultsContainer = document.getElementById('results-container');
    const loader = document.getElementById('loader');
    const resetBtn = document.getElementById('reset-btn');

    let currentStep = 1;
    const totalSteps = 3;

    // --- Navigation entre les étapes ---

    const updateSteps = () => {
        document.querySelectorAll('.form-step').forEach(step => step.classList.remove('active'));
        document.getElementById(`step-${currentStep}`).classList.add('active');

        document.querySelectorAll('.step').forEach(step => {
            const stepNum = parseInt(step.dataset.step);
            if (stepNum <= currentStep) {
                step.classList.add('active');
            } else {
                step.classList.remove('active');
            }
        });
    };

    document.querySelectorAll('.next-step').forEach(btn => {
        btn.addEventListener('click', () => {
            if (validateStep(currentStep)) {
                currentStep++;
                updateSteps();
            }
        });
    });

    document.querySelectorAll('.prev-step').forEach(btn => {
        btn.addEventListener('click', () => {
            currentStep--;
            updateSteps();
        });
    });

    const validateStep = (step) => {
        const inputs = document.querySelectorAll(`#step-${step} input`);
        let valid = true;
        inputs.forEach(input => {
            if (!input.checkValidity()) {
                input.reportValidity();
                valid = false;
            }
        });
        return valid;
    };

    // --- Soumission du formulaire ---

    form.addEventListener('submit', async (e) => {
        e.preventDefault();

        if (!validateStep(currentStep)) return;

        const formData = new FormData(form);
        const requestBody = {
            seconde: {},
            premiere: {},
            terminale: {}
        };

        // Transformer FormData en structure imbriquée
        for (let [key, value] of formData.entries()) {
            const [year, subject] = key.split('.');
            requestBody[year][subject] = parseFloat(value);
        }

        // Afficher loader
        formSection.classList.add('hidden');
        loader.classList.remove('hidden');

        try {
            const response = await fetch('/predict', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(requestBody)
            });

            if (!response.ok) throw new Error('Erreur lors de la prédiction');

            const data = await response.json();
            displayResults(data);
        } catch (error) {
            alert("Une erreur est survenue : " + error.message);
            formSection.classList.remove('hidden');
        } finally {
            loader.classList.add('hidden');
        }
    });

    // --- Affichage des résultats ---

    const displayResults = (data) => {
        resultsContainer.innerHTML = '';
        resultsSection.classList.remove('hidden');

        data.predictions.forEach((pred, index) => {
            const card = document.createElement('div');
            card.className = `filiere-card ${index === 0 ? 'top' : ''}`;

            const isSuccess = pred.probabilite_reussite === 1.0;
            const statusText = isSuccess ? 'Favorable' : 'Défavorable';
            const statusClass = isSuccess ? 'success-text' : 'failure-text';

            card.innerHTML = `
                <div class="card-main">
                    <div class="card-header">
                        <h3>${pred.filiere}</h3>
                    </div>
                    <div class="progress-container">
                        <div class="progress-bar">
                            <div class="progress" style="width: ${pred.pourcentage}%"></div>
                        </div>
                    </div>
                </div>
                <div class="status ${statusClass}">
                    ${pred.pourcentage.toFixed(1)}%<br>
                    <span>${statusText}</span>
                </div>
            `;
            resultsContainer.appendChild(card);
        });

        window.scrollTo({ top: 0, behavior: 'smooth' });
    };

    // --- Reset ---

    resetBtn.addEventListener('click', () => {
        resultsSection.classList.add('hidden');
        formSection.classList.remove('hidden');
        form.reset();
        currentStep = 1;
        updateSteps();
    });
});
