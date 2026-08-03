const fileInput = document.getElementById('file-input');
const dropZone = document.getElementById('drop-zone');
const loading = document.getElementById('loading');
const modelViewer = document.getElementById('model-viewer');
const viewerPlaceholder = document.getElementById('viewer-placeholder');

fileInput.addEventListener('change', handleFileUpload);

async function handleFileUpload(event) {
    const file = event.target.files[0];
    if (!file) return;

    // Switch UI to loading state
    dropZone.classList.add('hidden');
    loading.classList.remove('hidden');

    const formData = new FormData();
    formData.append('file', file);

    try {
        const response = await fetch('http://localhost:8000/api/generate-3d', {
            method: 'POST',
            body: formData
        });

        const data = await response.json();

        if (data.status === 'success') {
            // Load the new model and hide placeholder
            modelViewer.src = data.model_url;
            viewerPlaceholder.classList.add('hidden');
        } else {
            alert('Failed to generate 3D model.');
        }
    } catch (error) {
        console.error('Error:', error);
        alert('Server error. Make sure the FastAPI backend is running.');
    } finally {
        loading.classList.add('hidden');
        dropZone.classList.remove('hidden');
        fileInput.value = ''; 
    }
}