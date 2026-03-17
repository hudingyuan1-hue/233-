const text = 'Technical Artist & Indie Developer';
const typingElement = document.getElementById('typing');
let index = 0;

function type() {
    if (index < text.length) {
        typingElement.textContent += text.charAt(index);
        index++;
        setTimeout(type, 100);
    }
}

document.addEventListener('DOMContentLoaded', type);
