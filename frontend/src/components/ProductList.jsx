import { useState } from 'react'
import { productsAPI, aiAPI, marketplaceAPI } from '../services/api'

function ProductList({ products, onProductDeleted, onProductSelected, selectedProducts, onSelectionChange, loading }) {
  const [deletingId, setDeletingId] = useState(null)

  const handleDelete = async (id) => {
    if (!confirm('Are you sure you want to delete this product?')) return

    setDeletingId(id)
    try {
      await productsAPI.delete(id)
      onProductDeleted()
    } catch (error) {
      alert('Error deleting product')
    } finally {
      setDeletingId(null)
    }
  }

  const handleGenerateContent = async (productId) => {
    try {
      await aiAPI.generateListing(productId)
      alert('AI content generated successfully!')
      window.location.reload()
    } catch (error) {
      alert('Error generating AI content: ' + (error.response?.data?.detail || 'Unknown error'))
    }
  }

  const handleValidateProduct = async (productId) => {
    try {
      const response = await aiAPI.validateProduct(productId)
      const validation = response.data

      let message = `Product Validation Result:\n\n`
      message += `Valid: ${validation.is_valid ? 'Yes' : 'No'}\n\n`

      if (validation.missing_fields.length > 0) {
        message += `Missing Fields:\n${validation.missing_fields.join(', ')}\n\n`
      }

      if (validation.suggestions.length > 0) {
        message += `Suggestions:\n${validation.suggestions.join('\n')}\n\n`
      }

      if (validation.warnings.length > 0) {
        message += `Warnings:\n${validation.warnings.join('\n')}`
      }

      alert(message)
    } catch (error) {
      alert('Error validating product: ' + (error.response?.data?.detail || 'Unknown error'))
    }
  }

  const handleSubmitToMarketplace = async (productId) => {
    if (!confirm('Submit this product to Amazon? (Mock submission)')) return

    try {
      await marketplaceAPI.submitListing(productId)
      alert('Product submitted to Amazon successfully! (Mock)')
      window.location.reload()
    } catch (error) {
      alert('Error submitting to marketplace: ' + (error.response?.data?.detail || 'Unknown error'))
    }
  }

  const handleSelectionToggle = (productId) => {
    if (selectedProducts.includes(productId)) {
      onSelectionChange(selectedProducts.filter(id => id !== productId))
    } else {
      onSelectionChange([...selectedProducts, productId])
    }
  }

  const getStatusBadge = (status) => {
    const statusMap = {
      draft: 'badge-draft',
      ai_content_generated: 'badge-generated',
      user_approved: 'badge-approved',
      ready_for_amazon: 'badge-approved',
      listing_submitted: 'badge-submitted',
      listed_successfully: 'badge-success',
      failed: 'badge-failed',
      instagram_post_generated: 'badge-generated',
    }

    return <span className={`badge ${statusMap[status] || 'badge-draft'}`}>
      {status.replace(/_/g, ' ').toUpperCase()}
    </span>
  }

  if (loading) {
    return <div className="loading">Loading products...</div>
  }

  return (
    <div className="card">
      <div className="card-header">
        Your Products ({products.length})
      </div>

      {products.length === 0 ? (
        <div className="empty-state">
          <h3>No products imported yet</h3>
          <p>Upload an Excel sheet to create listings in bulk. Each row becomes a product and gets an Instagram draft automatically.</p>
          <div className="empty-steps">
            <span>1. Prepare Excel</span>
            <span>2. Import Products</span>
            <span>3. Generate Listings</span>
          </div>
        </div>
      ) : (
        <div style={{ overflowX: 'auto' }}>
          <table className="table">
            <thead>
              <tr>
                <th>
                  <input
                    type="checkbox"
                    onChange={(e) => {
                      if (e.target.checked) {
                        onSelectionChange(products.map(p => p.id))
                      } else {
                        onSelectionChange([])
                      }
                    }}
                    checked={selectedProducts.length === products.length && products.length > 0}
                  />
                </th>
                <th>Product Name</th>
                <th>Brand</th>
                <th>Price</th>
                <th>Stock</th>
                <th>Status</th>
                <th>Marketplace</th>
                <th>Actions</th>
              </tr>
            </thead>
            <tbody>
              {products.map((product) => (
                <tr key={product.id}>
                  <td>
                    <input
                      type="checkbox"
                      checked={selectedProducts.includes(product.id)}
                      onChange={() => handleSelectionToggle(product.id)}
                    />
                  </td>
                  <td>{product.product_name}</td>
                  <td>{product.brand || '-'}</td>
                  <td>${product.price}</td>
                  <td>{product.stock_quantity}</td>
                  <td>{getStatusBadge(product.status)}</td>
                  <td>{product.target_marketplace.toUpperCase()}</td>
                  <td>
                    <div style={{ display: 'flex', gap: '5px', flexWrap: 'wrap' }}>
                      <button
                        className="btn btn-primary"
                        style={{ fontSize: '12px', padding: '5px 10px' }}
                        onClick={() => handleValidateProduct(product.id)}
                      >
                        Validate
                      </button>
                      <button
                        className="btn btn-success"
                        style={{ fontSize: '12px', padding: '5px 10px' }}
                        onClick={() => handleGenerateContent(product.id)}
                      >
                        Generate AI
                      </button>
                      <button
                        className="btn btn-primary"
                        style={{ fontSize: '12px', padding: '5px 10px' }}
                        onClick={() => handleSubmitToMarketplace(product.id)}
                      >
                        Submit
                      </button>
                      <button
                        className="btn btn-danger"
                        style={{ fontSize: '12px', padding: '5px 10px' }}
                        onClick={() => handleDelete(product.id)}
                        disabled={deletingId === product.id}
                      >
                        {deletingId === product.id ? 'Deleting...' : 'Delete'}
                      </button>
                    </div>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  )
}

export default ProductList
