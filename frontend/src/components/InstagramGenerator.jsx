import { useState } from 'react'
import { aiAPI } from '../services/api'

function InstagramGenerator({ products, selectedProducts }) {
  const [formData, setFormData] = useState({
    post_description: '',
    template_id: 'fresh_ai',
    discount: '',
    target_audience: '',
    tone: 'friendly',
  })
  const [instagramPost, setInstagramPost] = useState(null)
  const [loading, setLoading] = useState(false)

  const handleChange = (e) => {
    setFormData({ ...formData, [e.target.name]: e.target.value })
  }

  const handleGenerate = async () => {
    if (selectedProducts.length === 0 && !formData.post_description.trim()) {
      alert('Describe the post you want to create or select products from the Products tab')
      return
    }

    setLoading(true)
    try {
      const response = await aiAPI.generateInstagramPost({
        product_ids: selectedProducts,
        ...formData,
      })
      setInstagramPost(response.data)
    } catch (error) {
      alert('Error generating Instagram post: ' + (error.response?.data?.detail || 'Unknown error'))
    } finally {
      setLoading(false)
    }
  }

  const handleCopy = (text) => {
    navigator.clipboard.writeText(text)
    alert('Copied to clipboard!')
  }

  return (
    <div className="card">
      <div className="card-header">Instagram Post Generator</div>

      <div className="alert alert-info" style={{ marginBottom: '20px' }}>
        Selected {selectedProducts.length} product(s). You can use selected products as context or describe a standalone post.
      </div>

      <div className="form-group">
        <label className="form-label">Post Description</label>
        <textarea
          name="post_description"
          className="form-textarea"
          placeholder="Describe what the Instagram post should say, promote, explain, or announce."
          value={formData.post_description}
          onChange={handleChange}
        />
      </div>

      <div className="grid">
        <div className="form-group">
          <label className="form-label">Template</label>
          <select
            name="template_id"
            className="form-select"
            value={formData.template_id}
            onChange={handleChange}
          >
            <option value="fresh_ai">Fresh from AI</option>
            <option value="product_launch">New Product Launch</option>
            <option value="storytelling">Brand Story</option>
            <option value="educational">Educational</option>
            <option value="social_proof">Social Proof</option>
          </select>
        </div>

        <div className="form-group">
          <label className="form-label">Target Audience (Optional)</label>
          <input
            type="text"
            name="target_audience"
            className="form-input"
            placeholder="e.g., fitness enthusiasts, home decorators"
            value={formData.target_audience}
            onChange={handleChange}
          />
        </div>

        <div className="form-group">
          <label className="form-label">Discount (Optional)</label>
          <input
            type="text"
            name="discount"
            className="form-input"
            placeholder="e.g., 20% OFF, Buy 1 Get 1"
            value={formData.discount}
            onChange={handleChange}
          />
        </div>

        <div className="form-group">
          <label className="form-label">Tone</label>
          <select
            name="tone"
            className="form-select"
            value={formData.tone}
            onChange={handleChange}
          >
            <option value="friendly">Friendly</option>
            <option value="professional">Professional</option>
            <option value="luxury">Luxury</option>
            <option value="local_shop">Local Shop</option>
            <option value="festive">Festive</option>
          </select>
        </div>
      </div>

      <button
        className="btn btn-primary"
        onClick={handleGenerate}
        disabled={loading || (selectedProducts.length === 0 && !formData.post_description.trim())}
      >
        {loading ? 'Generating...' : 'Generate Instagram Post'}
      </button>

      {instagramPost && (
        <div style={{ marginTop: '30px' }}>
          <div className="alert alert-success">
            Instagram post generated successfully!
          </div>

          <div style={{ marginTop: '20px' }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '10px' }}>
              <h3 style={{ fontSize: '1.2rem', margin: 0 }}>Caption</h3>
              <button
                className="btn btn-secondary"
                style={{ fontSize: '12px', padding: '5px 10px' }}
                onClick={() => handleCopy(instagramPost.caption)}
              >
                Copy
              </button>
            </div>
            <div className="card" style={{ padding: '15px', background: '#f8f9fa', whiteSpace: 'pre-line' }}>
              {instagramPost.caption}
            </div>
          </div>

          <div style={{ marginTop: '20px' }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '10px' }}>
              <h3 style={{ fontSize: '1.2rem', margin: 0 }}>Hashtags</h3>
              <button
                className="btn btn-secondary"
                style={{ fontSize: '12px', padding: '5px 10px' }}
                onClick={() => handleCopy(instagramPost.hashtags.map(h => h.startsWith('#') ? h : `#${h}`).join(' '))}
              >
                Copy
              </button>
            </div>
            <div className="card" style={{ padding: '15px', background: '#f8f9fa' }}>
              {instagramPost.hashtags.map(hashtag => (
                <span key={hashtag} style={{ marginRight: '8px', color: '#3498db' }}>
                  {hashtag.startsWith('#') ? hashtag : `#${hashtag}`}
                </span>
              ))}
            </div>
          </div>

          {instagramPost.banner_text && (
            <div style={{ marginTop: '20px' }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '10px' }}>
                <h3 style={{ fontSize: '1.2rem', margin: 0 }}>Banner Text</h3>
                <button
                  className="btn btn-secondary"
                  style={{ fontSize: '12px', padding: '5px 10px' }}
                  onClick={() => handleCopy(instagramPost.banner_text)}
                >
                  Copy
                </button>
              </div>
              <div className="card" style={{ padding: '15px', background: '#f8f9fa', whiteSpace: 'pre-line' }}>
                {instagramPost.banner_text}
              </div>
            </div>
          )}

          {instagramPost.promotional_copy && (
            <div style={{ marginTop: '20px' }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '10px' }}>
                <h3 style={{ fontSize: '1.2rem', margin: 0 }}>Promotional Copy</h3>
                <button
                  className="btn btn-secondary"
                  style={{ fontSize: '12px', padding: '5px 10px' }}
                  onClick={() => handleCopy(instagramPost.promotional_copy)}
                >
                  Copy
                </button>
              </div>
              <div className="card" style={{ padding: '15px', background: '#f8f9fa' }}>
                {instagramPost.promotional_copy}
              </div>
            </div>
          )}
        </div>
      )}
    </div>
  )
}

export default InstagramGenerator
