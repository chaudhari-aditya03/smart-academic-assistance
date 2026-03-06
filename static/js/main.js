// Book filter functionality
document.addEventListener('DOMContentLoaded', function () {
    // Subject filter buttons for books
    const filterBtns = document.querySelectorAll('.subject-filter-btn');
    filterBtns.forEach(btn => {
        btn.addEventListener('click', function () {
            filterBtns.forEach(b => {
                b.classList.remove('active', 'btn-primary');
                b.classList.add('btn-outline-primary');
            });
            this.classList.add('active', 'btn-primary');
            this.classList.remove('btn-outline-primary');
            filterBooks();
        });
    });

    // Book search
    const bookSearch = document.getElementById('bookSearch');
    if (bookSearch) {
        bookSearch.addEventListener('input', filterBooks);
    }

    // Paper filter
    const applyPaperFilter = document.getElementById('applyPaperFilter');
    if (applyPaperFilter) {
        applyPaperFilter.addEventListener('click', filterPapers);
    }

    // Paper subject/year dropdowns - also filter on change
    const paperSubjectFilter = document.getElementById('paperSubjectFilter');
    const paperYearFilter = document.getElementById('paperYearFilter');
    if (paperSubjectFilter) paperSubjectFilter.addEventListener('change', filterPapers);
    if (paperYearFilter) paperYearFilter.addEventListener('change', filterPapers);

    // Smooth scroll
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                e.preventDefault();
                target.scrollIntoView({ behavior: 'smooth' });
            }
        });
    });
});

function filterBooks() {
    const activeBtn = document.querySelector('.subject-filter-btn.active');
    const selectedSubject = activeBtn ? activeBtn.dataset.subject : 'all';
    const searchText = (document.getElementById('bookSearch')?.value || '').toLowerCase();

    const sections = document.querySelectorAll('.subject-books-section');
    sections.forEach(section => {
        const sectionSubject = section.dataset.subject;
        const showSection = selectedSubject === 'all' || sectionSubject === selectedSubject;
        let visibleCards = 0;

        const cards = section.querySelectorAll('.book-card-wrapper');
        cards.forEach(card => {
            const titleMatch = card.dataset.title?.includes(searchText);
            const authorMatch = card.dataset.author?.includes(searchText);
            const textMatch = !searchText || titleMatch || authorMatch;
            const show = showSection && textMatch;
            card.style.display = show ? '' : 'none';
            if (show) visibleCards++;
        });

        section.style.display = (showSection && (visibleCards > 0 || !searchText)) ? '' : 'none';
    });
}

function filterPapers() {
    const subject = document.getElementById('paperSubjectFilter')?.value || '';
    const year = document.getElementById('paperYearFilter')?.value || '';

    document.querySelectorAll('.paper-card').forEach(card => {
        const matchSubject = !subject || card.dataset.subject === subject;
        const matchYear = !year || card.dataset.year === year;
        card.style.display = matchSubject && matchYear ? '' : 'none';
    });
}

// Chat functionality
function scrollToBottom() {
    const chatMessages = document.getElementById('chatMessages');
    if (chatMessages) chatMessages.scrollTop = chatMessages.scrollHeight;
}

function appendMessage(text, isUser) {
    const chatMessages = document.getElementById('chatMessages');
    if (!chatMessages) return;

    const msgDiv = document.createElement('div');
    msgDiv.classList.add('message', isUser ? 'user-message' : 'ai-message');

    const bubble = document.createElement('div');
    bubble.classList.add('message-bubble');

    // Support newlines and basic markdown-like bold (**text**)
    const formatted = text
        .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
        .replace(/\n/g, '<br>');
    bubble.innerHTML = formatted;

    const time = document.createElement('div');
    time.classList.add('message-time');
    time.textContent = (isUser ? 'You' : 'AI Assistant') + ' \u2022 ' + new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });

    msgDiv.appendChild(bubble);
    msgDiv.appendChild(time);
    chatMessages.appendChild(msgDiv);
    scrollToBottom();
    return msgDiv;
}

function showLoadingDots() {
    const chatMessages = document.getElementById('chatMessages');
    if (!chatMessages) return null;

    const msgDiv = document.createElement('div');
    msgDiv.classList.add('message', 'ai-message');
    msgDiv.id = 'loadingDots';

    const bubble = document.createElement('div');
    bubble.classList.add('message-bubble');
    bubble.innerHTML = '<div class="loading-dots"><span></span><span></span><span></span></div>';

    msgDiv.appendChild(bubble);
    chatMessages.appendChild(msgDiv);
    scrollToBottom();
    return msgDiv;
}

function removeLoadingDots() {
    const dots = document.getElementById('loadingDots');
    if (dots) dots.remove();
}

async function sendMessage() {
    const input = document.getElementById('chatInput');
    if (!input) return;

    const message = input.value.trim();
    if (!message) return;

    input.value = '';
    document.getElementById('sendBtn').disabled = true;

    appendMessage(message, true);
    showLoadingDots();

    try {
        const response = await fetch('/api/chat', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ message: message })
        });
        const data = await response.json();
        removeLoadingDots();
        appendMessage(data.response, false);
    } catch (error) {
        removeLoadingDots();
        appendMessage('Sorry, I encountered an error. Please try again.', false);
    } finally {
        document.getElementById('sendBtn').disabled = false;
        input.focus();
    }
}

function handleChatKeydown(event) {
    if (event.key === 'Enter' && !event.shiftKey) {
        event.preventDefault();
        sendMessage();
    }
}

function sendSuggested(btn) {
    const input = document.getElementById('chatInput');
    if (input) {
        input.value = btn.textContent.trim();
        sendMessage();
    }
}
