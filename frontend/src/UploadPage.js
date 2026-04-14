import React, { useState } from 'react';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;

function UploadPage() {
  const [file, setFile] = useState(null);
  const [uploading, setUploading] = useState(false);
  const [message, setMessage] = useState('');
  const [status, setStatus] = useState(null);

  const checkStatus = async () => {
    try {
      const response = await fetch(`${BACKEND_URL}/api/upload-status`);
      const data = await response.json();
      setStatus(data);
    } catch (error) {
      console.error('Status check failed:', error);
    }
  };

  React.useEffect(() => {
    checkStatus();
  }, []);

  const handleFileChange = (e) => {
    setFile(e.target.files[0]);
    setMessage('');
  };

  const handleUpload = async () => {
    if (!file) {
      setMessage('Please select a file first');
      return;
    }

    setUploading(true);
    setMessage('Uploading... This may take a minute for large files.');

    const formData = new FormData();
    formData.append('file', file);

    try {
      const response = await fetch(`${BACKEND_URL}/api/upload-dataset`, {
        method: 'POST',
        body: formData,
      });

      const data = await response.json();
      
      if (data.status === 'success') {
        setMessage(`✅ ${data.message}`);
        checkStatus();
      } else {
        setMessage(`❌ Upload failed: ${data.message}`);
      }
    } catch (error) {
      setMessage(`❌ Upload error: ${error.message}`);
    } finally {
      setUploading(false);
    }
  };

  return (
    <div style={{ padding: '40px', maxWidth: '600px', margin: '0 auto', fontFamily: 'Arial, sans-serif' }}>
      <h1>📊 German Housing Dataset Upload</h1>
      <p>Upload your <code>immo_data.csv</code> file from the Kaggle dataset.</p>
      
      {status && status.uploaded && (
        <div style={{ padding: '15px', background: '#d4edda', border: '1px solid #c3e6cb', borderRadius: '4px', marginBottom: '20px' }}>
          <strong>✅ Dataset already uploaded!</strong>
          <p>Size: {status.size_mb.toFixed(2)} MB</p>
          <p>Path: {status.path}</p>
        </div>
      )}
      
      <div style={{ marginBottom: '20px' }}>
        <input 
          type="file" 
          accept=".csv" 
          onChange={handleFileChange}
          style={{ padding: '10px', width: '100%' }}
        />
      </div>
      
      <button 
        onClick={handleUpload}
        disabled={uploading || !file}
        style={{
          padding: '12px 24px',
          background: uploading ? '#ccc' : '#007bff',
          color: 'white',
          border: 'none',
          borderRadius: '4px',
          cursor: uploading ? 'not-allowed' : 'pointer',
          fontSize: '16px',
          fontWeight: 'bold'
        }}
      >
        {uploading ? 'Uploading...' : 'Upload Dataset'}
      </button>
      
      {message && (
        <div style={{ 
          marginTop: '20px', 
          padding: '15px', 
          background: message.includes('✅') ? '#d4edda' : '#f8d7da',
          border: `1px solid ${message.includes('✅') ? '#c3e6cb' : '#f5c6cb'}`,
          borderRadius: '4px'
        }}>
          {message}
        </div>
      )}
      
      <div style={{ marginTop: '30px', padding: '15px', background: '#e7f3ff', borderRadius: '4px' }}>
        <h3>Instructions:</h3>
        <ol>
          <li>Locate your <code>immo_data.csv</code> file (extracted from Kaggle)</li>
          <li>Click "Choose File" and select the CSV</li>
          <li>Click "Upload Dataset"</li>
          <li>Wait for confirmation (may take 30-60 seconds for large files)</li>
        </ol>
      </div>
    </div>
  );
}

export default UploadPage;
