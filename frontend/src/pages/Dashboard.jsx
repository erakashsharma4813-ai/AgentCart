import { useState, useEffect } from 'react'
import ProductForm from '../components/ProductForm'
import ProductList from '../components/ProductList'
import AIContentPreview from '../components/AIContentPreview'
import InstagramGenerator from '../components/InstagramGenerator'
import WorkflowTimeline from '../components/WorkflowTimeline'
import ReportSection from '../components/ReportSection'
import { productsAPI } from '../services/api'

function Dashboard({ user, onLogout }) {
  const [activeTab, setActiveTab] = useState('products')
  const [products, setProducts] = useState([])
  const [selectedProduct, setSelectedProduct] = useState(null)
  const [selectedProducts, setSelectedProducts] = useState([])
  const [loading, setLoading] = useState(false)

  useEffect(() => {
    loadProducts()
  }, [])

  const loadProducts = async () => {
    setLoading(true)
    try {
      const response = await productsAPI.getAll()
      setProducts(response.data)
    } catch (error) {
      console.error('Error loading products:', error)
    } finally {
      setLoading(false)
    }
  }

  const handleProductCreated = () => {
    loadProducts()
  }

  const handleProductUpdated = () => {
    loadProducts()
    setSelectedProduct(null)
  }

  const handleProductDeleted = () => {
    loadProducts()
  }

  const totalStock = products.reduce((sum, product) => sum + Number(product.stock_quantity || 0), 0)
  const draftCount = products.filter((product) => product.status === 'draft').length
  const submittedCount = products.filter((product) => product.status === 'listing_submitted').length

  return (
    <div>
      {/* Header */}
      <div style={{
        background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
        color: 'white',
        padding: '20px',
        boxShadow: '0 2px 4px rgba(0,0,0,0.1)'
      }}>
        <div className="container" style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
          <div>
            <h1 style={{ margin: 0, fontSize: '1.8rem' }}>Listora AI</h1>
            <p style={{ margin: '5px 0 0 0', opacity: 0.9 }}>
              Welcome, {user.full_name || user.username}
            </p>
          </div>
          <button onClick={onLogout} className="btn btn-secondary">
            Logout
          </button>
        </div>
      </div>

      {/* Main Content */}
      <div className="container">
        <div className="dashboard-summary">
          <div className="summary-card">
            <span>{products.length}</span>
            <p>Total Products</p>
          </div>
          <div className="summary-card">
            <span>{draftCount}</span>
            <p>Draft Listings</p>
          </div>
          <div className="summary-card">
            <span>{submittedCount}</span>
            <p>Submitted</p>
          </div>
          <div className="summary-card">
            <span>{totalStock}</span>
            <p>Units In Stock</p>
          </div>
        </div>

        {/* Tabs */}
        <div className="tabs">
          <button
            className={`tab ${activeTab === 'products' ? 'active' : ''}`}
            onClick={() => setActiveTab('products')}
          >
            Products
          </button>
          <button
            className={`tab ${activeTab === 'add-product' ? 'active' : ''}`}
            onClick={() => setActiveTab('add-product')}
          >
            Import Excel
          </button>
          <button
            className={`tab ${activeTab === 'ai-content' ? 'active' : ''}`}
            onClick={() => setActiveTab('ai-content')}
          >
            AI Content
          </button>
          <button
            className={`tab ${activeTab === 'instagram' ? 'active' : ''}`}
            onClick={() => setActiveTab('instagram')}
          >
            Instagram Posts
          </button>
          <button
            className={`tab ${activeTab === 'reports' ? 'active' : ''}`}
            onClick={() => setActiveTab('reports')}
          >
            Reports
          </button>
        </div>

        {/* Tab Content */}
        {activeTab === 'products' && (
          <ProductList
            products={products}
            onProductDeleted={handleProductDeleted}
            onProductSelected={setSelectedProduct}
            selectedProducts={selectedProducts}
            onSelectionChange={setSelectedProducts}
            loading={loading}
          />
        )}

        {activeTab === 'add-product' && (
          <ProductForm
            onProductCreated={handleProductCreated}
            product={selectedProduct}
            onProductUpdated={handleProductUpdated}
          />
        )}

        {activeTab === 'ai-content' && (
          <AIContentPreview
            products={products}
            onProductUpdated={loadProducts}
          />
        )}

        {activeTab === 'instagram' && (
          <InstagramGenerator
            products={products}
            selectedProducts={selectedProducts}
          />
        )}

        {activeTab === 'reports' && (
          <ReportSection
            products={products}
            selectedProducts={selectedProducts}
          />
        )}
      </div>
    </div>
  )
}

export default Dashboard
