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
    
    // Enable submit button if files exist
    submitBtn.disabled = files.length === 0;
    
    // Add event listeners to close (remove) buttons
    document.querySelectorAll('.close-btn').forEach(btn => {
        btn.addEventListener('click', function() {
            const index = parseInt(this.getAttribute('data-index'));
            files.splice(index, 1);
            updateFileList();
        });
    });

    fileInput.value = "";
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