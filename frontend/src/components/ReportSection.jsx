import { useState } from 'react'
import { reportsAPI } from '../services/api'

function ReportSection({ products, selectedProducts }) {
  const [loading, setLoading] = useState(false)
  const [whatsappMessage, setWhatsappMessage] = useState('')

  const handleDownloadExcel = async () => {
    const productIds = selectedProducts.length > 0 ? selectedProducts : products.map(p => p.id)

    if (productIds.length === 0) {
      alert('No products to generate report')
      return
    }

    setLoading(true)
    try {
      const response = await reportsAPI.downloadExcel(productIds)
      const url = window.URL.createObjectURL(new Blob([response.data]))
      const link = document.createElement('a')
      link.href = url
      link.setAttribute('download', 'product_listing_report.xlsx')
      document.body.appendChild(link)
      link.click()
      link.remove()
    } catch (error) {
      alert('Error downloading report: ' + (error.response?.data?.detail || 'Unknown error'))
    } finally {
      setLoading(false)
    }
  }

  const handleSendEmail = async () => {
    const productIds = selectedProducts.length > 0 ? selectedProducts : products.map(p => p.id)

    if (productIds.length === 0) {
      alert('No products to send report')
      return
    }

    setLoading(true)
    try {
      await reportsAPI.sendEmail(productIds)
      alert('Email report sent successfully! (Check console for mock email)')
    } catch (error) {
      alert('Error sending email: ' + (error.response?.data?.detail || 'Unknown error'))
    } finally {
      setLoading(false)
    }
  }

  const handleGenerateWhatsAppMessage = async () => {
    const productIds = selectedProducts.length > 0 ? selectedProducts : products.map(p => p.id)

    if (productIds.length === 0) {
      alert('No products to generate message')
      return
    }

    setLoading(true)
    try {
      const response = await reportsAPI.getWhatsAppMessage(productIds)
      setWhatsappMessage(response.data.message)
    } catch (error) {
      alert('Error generating WhatsApp message: ' + (error.response?.data?.detail || 'Unknown error'))
    } finally {
      setLoading(false)
    }
  }

  const handleCopyWhatsApp = () => {
    navigator.clipboard.writeText(whatsappMessage)
    alert('WhatsApp message copied to clipboard!')
  }

  return (
    <div className="card">
      <div className="card-header">Reports & Notifications</div>

      <div className="alert alert-info" style={{ marginBottom: '20px' }}>
        {selectedProducts.length > 0
          ? `${selectedProducts.length} product(s) selected`
          : `All ${products.length} products will be included in the report`}
      </div>

      <div style={{ display: 'flex', gap: '10px', marginBottom: '30px', flexWrap: 'wrap' }}>
        <button
          className="btn btn-primary"
          onClick={handleDownloadExcel}
          disabled={loading || products.length === 0}
        >
          {loading ? 'Generating...' : 'Download Excel Report'}
        </button>

        <button
          className="btn btn-success"
          onClick={handleSendEmail}
          disabled={loading || products.length === 0}
        >
          {loading ? 'Sending...' : 'Send Email Report'}
        </button>

        <button
          className="btn btn-secondary"
          onClick={handleGenerateWhatsAppMessage}
          disabled={loading || products.length === 0}
        >
          {loading ? 'Generating...' : 'Generate WhatsApp Message'}
        </button>
      </div>

      {whatsappMessage && (
        <div style={{ marginTop: '20px' }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '10px' }}>
            <h3 style={{ fontSize: '1.2rem', margin: 0 }}>WhatsApp Message</h3>
            <button
              className="btn btn-secondary"
              style={{ fontSize: '12px', padding: '5px 10px' }}
              onClick={handleCopyWhatsApp}
            >
              Copy Message
            </button>
          </div>
          <div className="card" style={{ padding: '15px', background: '#f8f9fa', whiteSpace: 'pre-line' }}>
            {whatsappMessage}
          </div>
          <p style={{ marginTop: '10px', color: '#666', fontSize: '14px' }}>
            Copy this message and send it via WhatsApp. WhatsApp API integration can be added later.
          </p>
        </div>
      )}

      <div style={{ marginTop: '30px' }}>
        <h3 style={{ fontSize: '1.2rem', marginBottom: '15px' }}>Product Summary</h3>
        <div className="grid">
          <div className="card" style={{ padding: '15px', background: '#e3f2fd', textAlign: 'center' }}>
            <div style={{ fontSize: '2rem', fontWeight: 'bold', color: '#1976d2' }}>
              {products.length}
            </div>
            <div style={{ color: '#666', marginTop: '5px' }}>Total Products</div>
          </div>

          <div className="card" style={{ padding: '15px', background: '#e8f5e9', textAlign: 'center' }}>
            <div style={{ fontSize: '2rem', fontWeight: 'bold', color: '#388e3c' }}>
              {products.filter(p => p.status === 'listed_successfully').length}
            </div>
            <div style={{ color: '#666', marginTop: '5px' }}>Listed Successfully</div>
          </div>

          <div className="card" style={{ padding: '15px', background: '#fff3e0', textAlign: 'center' }}>
            <div style={{ fontSize: '2rem', fontWeight: 'bold', color: '#f57c00' }}>
              {products.filter(p => p.status === 'draft' || p.status === 'ai_content_generated').length}
            </div>
            <div style={{ color: '#666', marginTop: '5px' }}>In Progress</div>
          </div>

          <div className="card" style={{ padding: '15px', background: '#ffebee', textAlign: 'center' }}>
            <div style={{ fontSize: '2rem', fontWeight: 'bold', color: '#d32f2f' }}>
              {products.filter(p => p.status === 'failed').length}
            </div>
            <div style={{ color: '#666', marginTop: '5px' }}>Failed</div>
          </div>
        </div>
      </div>
    </div>
  )
}

export default ReportSection
