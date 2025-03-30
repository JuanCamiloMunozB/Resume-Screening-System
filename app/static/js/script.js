const fileInput = document.getElementById('fileInput');
const fileList = document.getElementById('fileList');
const submitBtn = document.getElementById('submitBtn');
const uploadForm = document.getElementById('uploadForm');

// We'll keep a global array of selected files
let files = [];

fileInput.addEventListener('change', function(e) {
    const newFiles = Array.from(e.target.files);
    // Merge new files with existing ones
    files = [...files, ...newFiles];
    updateFileList();
});

function updateFileList() {
    fileList.innerHTML = '';
    
    files.forEach((file, index) => {
        const fileItem = document.createElement('div');
        fileItem.className = 'file-item';
        fileItem.innerHTML = `
            <div class="small-icon">PDF</div>
            <div class="file-name">
                ${file.name}
            </div>
            <div class="close-btn" data-index="${index}">&times;</div>
        `;
        fileList.appendChild(fileItem);
    });
    
    // Add event listeners to close (remove) buttons
    document.querySelectorAll('.close-btn').forEach(btn => {
        btn.addEventListener('click', function() {
            const index = parseInt(this.getAttribute('data-index'));
            files.splice(index, 1);
            updateFileList();
        });
    });

    fileInput.value = "";
    updateSubmitButtonState();
}

// Prevent default drag behaviors
['dragenter', 'dragover', 'dragleave', 'drop'].forEach(eventName => {
    document.querySelector('.upload-box').addEventListener(eventName, preventDefaults, false);
});

function preventDefaults(e) {
    e.preventDefault();
    e.stopPropagation();
}

// Highlight drop area when item is dragged over it
['dragenter', 'dragover'].forEach(eventName => {
    document.querySelector('.upload-box').addEventListener(eventName, highlight, false);
});

['dragleave', 'drop'].forEach(eventName => {
    document.querySelector('.upload-box').addEventListener(eventName, unhighlight, false);
});

function highlight() {
    document.querySelector('.upload-box').style.borderColor = '#00897b';
}

function unhighlight() {
    document.querySelector('.upload-box').style.borderColor = '#ccc';
}

// Handle dropped files
document.querySelector('.upload-box').addEventListener('drop', handleDrop, false);
function handleDrop(e) {
    const dt = e.dataTransfer;
    const newFiles = Array.from(dt.files);
    files = [...files, ...newFiles];
    updateFileList();
}

// Before submitting, we must reassign the combined file list
uploadForm.addEventListener('submit', function(e) {
    // Create a new DataTransfer to hold *all* files
    const dataTransfer = new DataTransfer();
    for (const file of files) {
        dataTransfer.items.add(file);
    }
    // Reassign fileInput.files to include everything
    fileInput.files = dataTransfer.files;
});

function setupTagInput(inputId, containerId, hiddenInputId) {
    const input = document.getElementById(inputId);
    const container = document.getElementById(containerId);
    const hiddenInput = document.getElementById(hiddenInputId);
    let values = [];
    
    input.addEventListener('keypress', function(event) {
        if (event.key === 'Enter' && input.value.trim() !== '') {
            event.preventDefault();
            addTag(input.value.trim());
            input.value = '';
        }
    });
    
    function addTag(text) {
        values.push(text);
        updateHiddenInput();
        
        const tag = document.createElement('div');
        tag.classList.add('tag');
        tag.textContent = text;
        
        const closeBtn = document.createElement('span');
        closeBtn.classList.add('close-btn');
        closeBtn.innerHTML = '&times;';
        closeBtn.addEventListener('click', function() {
            removeTag(text, tag);
        });
        
        tag.appendChild(closeBtn);
        container.appendChild(tag);
        
        updateSubmitButtonState();
    }
    
    function removeTag(text, tagElement) {
        values = values.filter(val => val !== text);
        updateHiddenInput();
        container.removeChild(tagElement);
        updateSubmitButtonState();
    }
    
    function updateHiddenInput() {
        hiddenInput.value = JSON.stringify(values);
    }
}

function updateSubmitButtonState() {
    // Verificar que se tenga al menos un archivo
    const isFilesValid = files.length > 0;
    // Verificar que cada campo de tags tenga al menos un valor
    const skills = JSON.parse(document.getElementById('hidden-skills').value || '[]');
    const experience = JSON.parse(document.getElementById('hidden-experience').value || '[]');
    const education = JSON.parse(document.getElementById('hidden-education').value || '[]');
    const isTagsValid = skills.length > 0 && experience.length > 0 && education.length > 0;
    
    submitBtn.disabled = !(isFilesValid && isTagsValid);
}

document.addEventListener('DOMContentLoaded', function() {
    setupTagInput('skills', 'skills-container', 'hidden-skills');
    setupTagInput('experience', 'experience-container', 'hidden-experience');
    setupTagInput('education', 'education-container', 'hidden-education');
    // Inicialmente se verifica el estado del botón de enviar
    updateSubmitButtonState();
});
