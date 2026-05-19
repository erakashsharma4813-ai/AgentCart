import { useState } from 'react'
import { aiAPI, productsAPI } from '../services/api'

function AIContentPreview({ products, onProductUpdated }) {
  const [selectedProductId, setSelectedProductId] = useState('')
  const [aiContent, setAiContent] = useState(null)
  const [loading, setLoading] = useState(false)
  const [applying, setApplying] = useState(false)

  const handleGenerateContent = async () => {
    if (!selectedProductId) {
      alert('Please select a product')
      return
    }

    setLoading(true)
    try {
      const response = await aiAPI.generateListing(selectedProductId)
      setAiContent(response.data)
    } catch (error) {
      alert('Error generating content: ' + (error.response?.data?.detail || 'Unknown error'))
    } finally {
      setLoading(false)
    }
  }

  const handleApplyContent = async () => {
    if (!aiContent || !selectedProductId) return

    setApplying(true)
    try {
      await productsAPI.update(selectedProductId, {
        long_description: aiContent.description,
        bullet_points: aiContent.bullet_points,
        seo_keywords: aiContent.seo_keywords,
        approved_by_user: true,
        status: 'user_approved',
      })
      alert('AI content applied successfully!')
      onProductUpdated()
      setAiContent(null)
      setSelectedProductId('')
    } catch (error) {
      alert('Error applying content: ' + (error.response?.data?.detail || 'Unknown error'))
    } finally {
      setApplying(false)
    }
  }

  return (
    <div className="card">
      <div className="card-header">AI Content Generation</div>

      <div className="form-group">
        <label className="form-label">Select Product</label>
        <select
          className="form-select"
          value={selectedProductId}
          onChange={(e) => setSelectedProductId(e.target.value)}
        >
          <option value="">-- Select a product --</option>
          {products.map((product) => (
            <option key={product.id} value={product.id}>
              {product.product_name}
            </option>
          ))}
        </select>
      </div>

      <button
        className="btn btn-primary"
        onClick={handleGenerateContent}
        disabled={loading || !selectedProductId}
      >
        {loading ? 'Generating...' : 'Generate AI Content'}
      </button>

      {aiContent && (
        <div style={{ marginTop: '30px' }}>
          <div className="alert alert-success">
            AI content generated successfully! Review and apply to your product.
          </div>

          <div style={{ marginTop: '20px' }}>
            <h3 style={{ fontSize: '1.2rem', marginBottom: '10px' }}>Title</h3>
            <div className="card" style={{ padding: '15px', background: '#f8f9fa' }}>
              {aiContent.title}
            </div>
          </div>

          <div style={{ marginTop: '20px' }}>
            <h3 style={{ fontSize: '1.2rem', marginBottom: '10px' }}>Description</h3>
            <div className="card" style={{ padding: '15px', background: '#f8f9fa', whiteSpace: 'pre-line' }}>
              {aiContent.description}
            </div>
          </div>

          <div style={{ marginTop: '20px' }}>
            <h3 style={{ fontSize: '1.2rem', marginBottom: '10px' }}>Bullet Points</h3>
            <div className="card" style={{ padding: '15px', background: '#f8f9fa' }}>
              <ul style={{ marginLeft: '20px' }}>
                {aiContent.bullet_points.map((point, index) => (
                  <li key={index} style={{ marginBottom: '8px' }}>{point}</li>
                ))}
              </ul>
            </div>
          </div>

          <div style={{ marginTop: '20px' }}>
            <h3 style={{ fontSize: '1.2rem', marginBottom: '10px' }}>SEO Keywords</h3>
            <div className="card" style={{ padding: '15px', background: '#f8f9fa' }}>
              {aiContent.seo_keywords.join(', ')}
            </div>
          </div>

          <div style={{ marginTop: '20px', display: 'flex', gap: '10px' }}>
            <button
              className="btn btn-success"
              onClick={handleApplyContent}
              disabled={applying}
            >
              {applying ? 'Applying...' : 'Apply to Product'}
            </button>
            <button
              className="btn btn-secondary"
              onClick={() => setAiContent(null)}
            >
              Discard
            </button>
          </div>
        </div>
      )}
    </div>
  )
}

export default AIContentPreview
