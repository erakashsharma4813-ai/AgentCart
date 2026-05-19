import { useState } from 'react'
import { productsAPI } from '../services/api'

const requiredColumns = ['Product Name', 'Price']
const optionalColumns = [
  'Brand',
  'Category',
  'Sub Category',
  'SKU',
  'Discount Price',
  'Stock Quantity',
  'Short Description',
  'Long Description',
  'Bullet Points',
  'SEO Keywords',
  'Color',
  'Material',
  'Weight',
  'Dimensions',
  'Warranty',
  'Shipping Information',
  'Return Policy',
  'Target Marketplace',
]

function ProductForm({ onProductCreated }) {
  const [file, setFile] = useState(null)
  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState(null)
  const [error, setError] = useState('')

  const handleUpload = async (event) => {
    event.preventDefault()
    setError('')
    setResult(null)

    if (!file) {
      setError('Choose an Excel file first')
      return
    }

    setLoading(true)
    try {
      const response = await productsAPI.importExcel(file)
      setResult(response.data)
      setFile(null)
      event.target.reset()
      if (onProductCreated) onProductCreated()
    } catch (err) {
      setError(err.response?.data?.detail || 'Excel import failed')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="import-layout">
      <div className="card import-panel">
        <div className="card-header">Import Products From Excel</div>

        {error && <div className="alert alert-error">{error}</div>}

        <form onSubmit={handleUpload}>
          <div className="upload-zone">
            <div className="upload-icon">XLSX</div>
            <div>
              <h3>Upload your product sheet</h3>
              <p>One row becomes one product listing. Instagram drafts are created automatically after import.</p>
            </div>
            <input
              type="file"
              className="form-input"
              accept=".xlsx,.xlsm"
              onChange={(event) => setFile(event.target.files?.[0] || null)}
            />
          </div>

          {file && (
            <div className="file-pill">
              <span>{file.name}</span>
              <span>{Math.ceil(file.size / 1024)} KB</span>
            </div>
          )}

          <button type="submit" className="btn btn-primary" disabled={loading}>
            {loading ? 'Importing Products...' : 'Import Excel Sheet'}
          </button>
        </form>

        {result && (
          <div className="import-result">
            <div className="metric-card success">
              <span>{result.imported_count}</span>
              <p>Imported</p>
            </div>
            <div className="metric-card warning">
              <span>{result.failed_count}</span>
              <p>Failed Rows</p>
            </div>
            {result.errors.length > 0 && (
              <div className="import-errors">
                {result.errors.map((item) => (
                  <div key={item.row}>
                    Row {item.row}: {item.error}
                  </div>
                ))}
              </div>
            )}
          </div>
        )}
      </div>

      <div className="card">
        <div className="card-header">Excel Format</div>
        <div className="column-section">
          <h3>Required Columns</h3>
          <div className="column-tags">
            {requiredColumns.map((column) => (
              <span key={column}>{column}</span>
            ))}
          </div>
        </div>
        <div className="column-section">
          <h3>Optional Columns</h3>
          <div className="column-tags">
            {optionalColumns.map((column) => (
              <span key={column}>{column}</span>
            ))}
          </div>
        </div>
        <div className="sheet-example">
          <div>Product Name | Brand | Price | Stock Quantity | Category</div>
          <div>Cotton Kurta | My Store | 899 | 40 | Clothing</div>
        </div>
      </div>
    </div>
  )
}

export default ProductForm
