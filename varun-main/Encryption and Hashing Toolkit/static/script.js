// Load project info on page load
window.addEventListener('load', function() {
    loadProjectInfo();
    loadComparison();
});

function loadProjectInfo() {
    fetch('/api/project-info')
        .then(r => r.json())
        .then(data => {
            document.getElementById('project-title').textContent = data.title;
            document.getElementById('project-abstract').textContent = data.abstract;
            document.getElementById('project-problem').textContent = data.problem_statement;
            
            let primaryObjList = document.getElementById('project-objectives-primary');
            data.objectives.primary.forEach(obj => {
                let li = document.createElement('li');
                li.textContent = obj;
                primaryObjList.appendChild(li);
            });
            
            let scopeList = document.getElementById('project-scope');
            data.scope.forEach(item => {
                let li = document.createElement('li');
                li.textContent = item;
                scopeList.appendChild(li);
            });
            
            let techTable = document.getElementById('tech-table');
            const tech = data.technologies;
            techTable.innerHTML += `
                <tr><td style="padding: 10px; border: 1px solid #e0e0e0;">Programming Language</td><td style="padding: 10px; border: 1px solid #e0e0e0;">${tech.programming}</td></tr>
                <tr><td style="padding: 10px; border: 1px solid #e0e0e0;">Web Framework</td><td style="padding: 10px; border: 1px solid #e0e0e0;">${tech.web_framework}</td></tr>
                <tr><td style="padding: 10px; border: 1px solid #e0e0e0;">AES Encryption</td><td style="padding: 10px; border: 1px solid #e0e0e0;">${tech.aes_encryption}</td></tr>
                <tr><td style="padding: 10px; border: 1px solid #e0e0e0;">RSA Encryption</td><td style="padding: 10px; border: 1px solid #e0e0e0;">${tech.rsa_encryption}</td></tr>
                <tr><td style="padding: 10px; border: 1px solid #e0e0e0;">Frontend</td><td style="padding: 10px; border: 1px solid #e0e0e0;">${tech.frontend}</td></tr>
            `;
            
            let advList = document.getElementById('project-advantages');
            data.advantages.forEach(adv => {
                let li = document.createElement('li');
                li.textContent = adv;
                advList.appendChild(li);
            });
            
            let limList = document.getElementById('project-limitations');
            data.limitations.forEach(lim => {
                let li = document.createElement('li');
                li.textContent = lim;
                limList.appendChild(li);
            });
            
            let futureList = document.getElementById('project-future');
            data.future_enhancements.forEach(enh => {
                let li = document.createElement('li');
                li.textContent = enh;
                futureList.appendChild(li);
            });
        });
}

function loadComparison() {
    fetch('/api/comparison')
        .then(r => r.json())
        .then(data => {
            let tbody = document.getElementById('comparison-tbody');
            tbody.innerHTML = '';
            
            const params = ['name', 'type', 'encryption_speed', 'decryption_speed', 'security', 'key_management', 'file_encryption', 'message_encryption', 'key_size'];
            const labels = ['Algorithm', 'Type', 'Encryption Speed', 'Decryption Speed', 'Security Level', 'Key Management', 'File Encryption', 'Message Encryption', 'Key Size'];
            
            for (let i = 0; i < params.length; i++) {
                let row = document.createElement('tr');
                let aesVal = data.algorithms[0][params[i]];
                let rsaVal = data.algorithms[1][params[i]];
                row.innerHTML = `
                    <td><strong>${labels[i]}</strong></td>
                    <td>${aesVal}</td>
                    <td>${rsaVal}</td>
                `;
                tbody.appendChild(row);
            }
        });
}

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

function aesEncrypt() {
    const message = document.getElementById('aes-message').value;
    if (!message) {
        showStatus('error', 'Please enter a message', 'aes-status');
        return;
    }
    
    fetch('/api/aes/encrypt', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({message})
    })
    .then(r => r.json())
    .then(data => {
        if (data.success) {
            document.getElementById('aes-ciphertext').value = data.ciphertext;
            document.getElementById('aes-encrypt-time').textContent = `⏱️ Time: ${data.time}`;
            document.getElementById('aes-output').innerHTML = `
                <div class="output-section success">
                    <div class="output-label">✓ Encrypted Successfully</div>
                    <div class="output-label">Key (Base64):</div>
                    <div class="output-text">${data.key}</div>
                    <button class="copy-btn" onclick="copyToClipboard('${data.key}')">Copy Key</button>
                </div>
            `;
        } else {
            showStatus('error', 'Error: ' + data.error, 'aes-status');
        }
    });
}

function aesDecrypt() {
    const ciphertext = document.getElementById('aes-ciphertext').value;
    if (!ciphertext) {
        showStatus('error', 'Please enter ciphertext', 'aes-status');
        return;
    }
    
    fetch('/api/aes/decrypt', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({ciphertext})
    })
    .then(r => r.json())
    .then(data => {
        if (data.success) {
            document.getElementById('aes-decrypt-time').textContent = `⏱️ Time: ${data.time}`;
            document.getElementById('aes-output').innerHTML = `
                <div class="output-section success">
                    <div class="output-label">✓ Decrypted Successfully</div>
                    <div class="output-label">Plaintext:</div>
                    <div class="output-text">${data.plaintext}</div>
                    <button class="copy-btn" onclick="copyToClipboard('${data.plaintext}')">Copy</button>
                </div>
            `;
        } else {
            showStatus('error', 'Error: ' + data.error, 'aes-status');
        }
    });
}

function aesEncryptFile() {
    const file = document.getElementById('aes-file').files[0];
    if (!file) {
        showStatus('error', 'Please select a file', 'aes-status');
        return;
    }
    
    const formData = new FormData();
    formData.append('file', file);
    
    fetch('/api/aes/encrypt-file', {
        method: 'POST',
        body: formData
    })
    .then(r => r.json())
    .then(data => {
        if (data.success) {
            document.getElementById('aes-file-ciphertext').value = data.ciphertext;
            document.getElementById('aes-file-encrypt-time').textContent = `⏱️ Time: ${data.time}`;
            document.getElementById('aes-output').innerHTML = `
                <div class="output-section success">
                    <div class="output-label">✓ File Encrypted Successfully</div>
                    <div class="output-label">Filename: ${data.filename}</div>
                    <div class="output-label">Key (Base64):</div>
                    <div class="output-text">${data.key}</div>
                    <button class="copy-btn" onclick="copyToClipboard('${data.key}')">Copy Key</button>
                </div>
            `;
        } else {
            showStatus('error', 'Error: ' + data.error, 'aes-status');
        }
    });
}

function aesDecryptFile() {
    const ciphertext = document.getElementById('aes-file-ciphertext').value;
    if (!ciphertext) {
        showStatus('error', 'Please enter encrypted data', 'aes-status');
        return;
    }
    
    fetch('/api/aes/decrypt-file', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({ciphertext})
    })
    .then(r => r.json())
    .then(data => {
        if (data.success) {
            document.getElementById('aes-file-decrypt-time').textContent = `⏱️ Time: ${data.time}`;
            document.getElementById('aes-output').innerHTML = `
                <div class="output-section success">
                    <div class="output-label">✓ File Decrypted Successfully</div>
                    <div class="output-label">Decrypted Data (Base64):</div>
                    <div class="output-text" style="word-break: break-all;">${data.data.substring(0, 200)}${data.data.length > 200 ? '...' : ''}</div>
                    <button class="copy-btn" onclick="copyToClipboard('${data.data}')">Copy Data</button>
                </div>
            `;
        } else {
            showStatus('error', 'Error: ' + data.error, 'aes-status');
        }
    });
}

function rsaGenerate() {
    fetch('/api/rsa/generate', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'}
    })
    .then(r => r.json())
    .then(data => {
        if (data.success) {
            document.getElementById('rsa-keygen-time').textContent = `⏱️ Time: ${data.time}`;
            showStatus('success', 'RSA keys generated successfully!', 'rsa-status');
        } else {
            showStatus('error', 'Error: ' + data.error, 'rsa-status');
        }
    });
}

function rsaEncrypt() {
    const message = document.getElementById('rsa-message').value;
    if (!message) {
        showStatus('error', 'Please enter a message', 'rsa-status');
        return;
    }
    
    fetch('/api/rsa/encrypt', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({message})
    })
    .then(r => r.json())
    .then(data => {
        if (data.success) {
            document.getElementById('rsa-ciphertext').value = data.ciphertext;
            document.getElementById('rsa-encrypt-time').textContent = `⏱️ Time: ${data.time}`;
            document.getElementById('rsa-output').innerHTML = `
                <div class="output-section success">
                    <div class="output-label">✓ Encrypted Successfully</div>
                    <button class="copy-btn" onclick="copyToClipboard('${data.ciphertext}')">Copy</button>
                </div>
            `;
        } else {
            showStatus('error', 'Error: ' + data.error, 'rsa-status');
        }
    });
}

function rsaDecrypt() {
    const ciphertext = document.getElementById('rsa-ciphertext').value;
    if (!ciphertext) {
        showStatus('error', 'Please enter ciphertext', 'rsa-status');
        return;
    }
    
    fetch('/api/rsa/decrypt', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({ciphertext})
    })
    .then(r => r.json())
    .then(data => {
        if (data.success) {
            document.getElementById('rsa-decrypt-time').textContent = `⏱️ Time: ${data.time}`;
            document.getElementById('rsa-output').innerHTML = `
                <div class="output-section success">
                    <div class="output-label">✓ Decrypted Successfully</div>
                    <div class="output-label">Plaintext:</div>
                    <div class="output-text">${data.plaintext}</div>
                    <button class="copy-btn" onclick="copyToClipboard('${data.plaintext}')">Copy</button>
                </div>
            `;
        } else {
            showStatus('error', 'Error: ' + data.error, 'rsa-status');
        }
    });
}

function hashData() {
    const message = document.getElementById('hash-message').value;
    if (!message) {
        showStatus('error', 'Please enter a message', 'hash-status');
        return;
    }
    
    fetch('/api/hash', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({message})
    })
    .then(r => r.json())
    .then(data => {
        if (data.success) {
            document.getElementById('hash-time').textContent = `⏱️ Time: ${data.time}`;
            document.getElementById('hash-output').innerHTML = `
                <div class="output-section success">
                    <div class="output-label">✓ Hash Generated Successfully</div>
                    <div class="output-label">SHA-256 Hash:</div>
                    <div class="output-text">${data.hash}</div>
                    <button class="copy-btn" onclick="copyToClipboard('${data.hash}')">Copy Hash</button>
                </div>
            `;
        } else {
            showStatus('error', 'Error: ' + data.error, 'hash-status');
        }
    });
}

function copyToClipboard(text) {
    navigator.clipboard.writeText(text).then(() => {
        alert('Copied to clipboard!');
    });
}
