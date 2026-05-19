import { useState, useEffect } from 'react'
import { workflowAPI } from '../services/api'

function WorkflowTimeline({ workflowId }) {
  const [workflow, setWorkflow] = useState(null)
  const [loading, setLoading] = useState(false)

  useEffect(() => {
    if (workflowId) {
      loadWorkflow()
    }
  }, [workflowId])

  const loadWorkflow = async () => {
    setLoading(true)
    try {
      const response = await workflowAPI.getStatus(workflowId)
      setWorkflow(response.data)
    } catch (error) {
      console.error('Error loading workflow:', error)
    } finally {
      setLoading(false)
    }
  }

  if (!workflowId) {
    return (
      <div className="card">
        <div className="card-header">Workflow Status</div>
        <p style={{ textAlign: 'center', color: '#999', padding: '40px' }}>
          No workflow in progress
        </p>
      </div>
    )
  }

  if (loading) {
    return <div className="loading">Loading workflow...</div>
  }

  if (!workflow) {
    return null
  }

  return (
    <div className="card">
      <div className="card-header">Workflow Status</div>

      <div style={{ marginBottom: '20px' }}>
        <p><strong>Workflow ID:</strong> {workflow.id}</p>
        <p><strong>Type:</strong> {workflow.workflow_type}</p>
        <p><strong>Status:</strong> <span className={`badge badge-${workflow.status}`}>{workflow.status}</span></p>
        <p><strong>Progress:</strong> {workflow.current_step} / {workflow.total_steps} steps</p>
      </div>

      <div className="timeline">
        {workflow.steps && workflow.steps.map((step, index) => (
          <div key={step.id} className="timeline-item">
            <div>
              <strong>{step.agent_name}</strong>
              <span className={`badge badge-${step.status}`} style={{ marginLeft: '10px' }}>
                {step.status}
              </span>
            </div>
            <div style={{ color: '#666', fontSize: '14px', marginTop: '5px' }}>
              {step.requires_approval && !step.user_approved && (
                <span style={{ color: '#f39c12' }}>Waiting for approval</span>
              )}
              {step.error_message && (
                <span style={{ color: '#e74c3c' }}>{step.error_message}</span>
              )}
            </div>
          </div>
        ))}
      </div>
    </div>
  )
}

export default WorkflowTimeline
