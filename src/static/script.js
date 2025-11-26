function addInput() {
    const container = document.getElementById('input-container');
    const input = document.createElement('input');
    input.type = 'text';
    input.className = 'number-input';
    input.placeholder = 'Enter number...';

    // Animation for new input
    input.style.opacity = '0';
    input.style.transform = 'translateY(-10px)';
    container.appendChild(input);

    // Trigger reflow
    input.offsetHeight;

    input.style.opacity = '1';
    input.style.transform = 'translateY(0)';
}

async function calculate() {
    const inputs = document.querySelectorAll('.number-input');
    const values = Array.from(inputs).map(input => input.value).filter(val => val.trim() !== '');

    if (values.length < 2) {
        alert("Please enter at least two numbers.");
        return;
    }

    const resultArea = document.getElementById('result-area');
    const resultDisplay = document.getElementById('result-display');
    const loadingBar = document.getElementById('loading-bar');

    // Loading state
    resultArea.classList.add('loading');
    // resultDisplay.style.opacity = '0.5'; // Don't fade out, keep it snappy
    loadingBar.style.width = '100%';

    try {
        const response = await fetch('/add', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ numbers: values })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || 'Calculation failed');
        }

        // Success state
        resultDisplay.textContent = data.result;
        resultDisplay.style.color = 'var(--success-color)';

        // Refresh history
        fetchHistory();

    } catch (error) {
        resultDisplay.textContent = "Error";
        resultDisplay.style.color = 'var(--error-color)';
        console.error(error);
        alert(error.message);
    } finally {
        // Reset loading state
        resultArea.classList.remove('loading');
        resultDisplay.style.opacity = '1';
        loadingBar.style.width = '0%'; // Reset immediately
    }
}

// Add enter key support
document.addEventListener('keypress', function (e) {
    if (e.key === 'Enter') {
        calculate();
    }
});

async function fetchHistory() {
    try {
        const response = await fetch('/history');
        const data = await response.json();

        const list = document.getElementById('history-list');
        list.innerHTML = '';

        data.history.forEach(item => {
            const div = document.createElement('div');
            div.className = 'history-item';

            const numsStr = item.numbers.join(' + ');

            div.innerHTML = `
                <span class="nums" title="${numsStr}">${numsStr}</span>
                <span class="res">= ${item.result}</span>
            `;
            list.appendChild(div);
        });
    } catch (error) {
        console.error("Failed to fetch history", error);
    }
}

// Initial fetch
// Initial fetch
fetchHistory();

// Voice Input Logic
function startVoiceInput() {
    if (!('webkitSpeechRecognition' in window) && !('SpeechRecognition' in window)) {
        alert("Your browser does not support voice input. Please try Chrome or Edge.");
        return;
    }

    const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
    const recognition = new SpeechRecognition();

    recognition.continuous = false;
    recognition.interimResults = false;
    recognition.lang = 'en-US';

    const micBtn = document.getElementById('mic-btn');
    micBtn.classList.add('listening');
    micBtn.textContent = "Listening...";

    recognition.onresult = function (event) {
        const transcript = event.results[0][0].transcript;
        console.log("Heard:", transcript);
        processVoiceCommand(transcript);
    };

    recognition.onerror = function (event) {
        console.error("Speech recognition error", event.error);
        alert("Voice input error: " + event.error);
        stopListening();
    };

    recognition.onend = function () {
        stopListening();
    };

    recognition.start();
}

function stopListening() {
    const micBtn = document.getElementById('mic-btn');
    micBtn.classList.remove('listening');
    micBtn.textContent = "🎤 Voice";
}

function processVoiceCommand(text) {
    // Extract numbers from the text using regex
    // Matches integers and decimals
    const numbers = text.match(/-?\d+(\.\d+)?/g);

    if (!numbers || numbers.length < 2) {
        alert(`Could not detect enough numbers in: "${text}". Please say something like "Add 5 and 10".`);
        return;
    }

    // Clear existing inputs
    const container = document.getElementById('input-container');
    container.innerHTML = '';

    // Create inputs for each detected number
    numbers.forEach(num => {
        const input = document.createElement('input');
        input.type = 'text';
        input.className = 'number-input';
        input.value = num;
        // Apply styles directly or rely on class (class is better)
        // Re-apply animation styles if needed, but class handles basic look
        container.appendChild(input);
    });

    // Auto-compute
    calculate();
}
