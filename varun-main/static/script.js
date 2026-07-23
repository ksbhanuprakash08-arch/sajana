function switchTab(tabName) {
    document.querySelectorAll('.tab-content').forEach(el => el.classList.remove('active'));
    document.querySelectorAll('.tab-btn').forEach(el => el.classList.remove('active'));
    
    document.getElementById(tabName).classList.add('active');
    event.target.classList.add('active');
}

function switchAESMode(mode) {
    document.getElementById('aes-text-mode').style.display = mode === 'text' ? 'block' : 'none';
    document.getElementById('aes-file-mode').style.display = mode === 'file' ? 'block' : 'none';
    
    document.getElementById('aes-text-btn').style.background = mode === 'text' ? '#667eea' : 'white';
    document.getElementById('aes-text-btn').style.color = mode === 'text' ? 'white' : '#667eea';
    document.getElementById('aes-file-btn').style.background = mode === 'file' ? '#667eea' : 'white';
    document.getElementById('aes-file-btn').style.color = mode === 'file' ? 'white' : '#667eea';
}

function switchRSAMode(mode) {
    document.getElementById('rsa-text-mode').style.display = mode === 'text' ? 'block' : 'none';
    document.getElementById('rsa-file-mode').style.display = mode === 'file' ? 'block' : 'none';
    
    document.getElementById('rsa-text-btn').style.background = mode === 'text' ? '#667eea' : 'white';
    document.getElementById('rsa-text-btn').style.color = mode === 'text' ? 'white' : '#667eea';
    document.getElementById('rsa-file-btn').style.background = mode === 'file' ? '#667eea' : 'white';
    document.getElementById('rsa-file-btn').style.color = mode === 'file' ? 'white' : '#667eea';
}

function showStatus(type, message, statusId) {
    const status = document.getElementById(statusId);
    status.textContent = message;
    status.className = `status show ${type}`;
    setTimeout(() => status.classList.remove('show'), 5000);
}

function showDemoMessage(type) {
    if (type === 'aes') {
        showStatus('success', 'This is a demo! Run the Flask server locally for real encryption.', 'aes-status');
    } else if (type === 'rsa-keygen') {
        showStatus('success', 'This is a demo! Run the Flask server locally for real key generation.', 'rsa-status');
    } else if (type === 'rsa') {
        showStatus('success', 'This is a demo! Run the Flask server locally for real encryption.', 'rsa-status');
    } else if (type === 'hash') {
        showStatus('success', 'This is a demo! Run the Flask server locally for real hashing.', 'hash-status');
    }
}

function copyToClipboard(text) {
    navigator.clipboard.writeText(text).then(() => {
        alert('Copied to clipboard!');
    });
}
