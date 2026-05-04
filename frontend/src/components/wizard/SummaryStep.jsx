import React, { useState } from 'react'
import { useResumeStore } from '../../store/resumeStore'
import { apiService } from '../../services/api'

export default function SummaryStep() {
  const { name, skills, experience, summaryDraft, setSummaryDraft, setSummary } = useResumeStore()
  const [isLoadingDraft, setIsLoadingDraft] = useState(false)

  const handleGenerateDraft = async () => {
    if (!name || skills.length === 0) {
      alert('Please fill in name and add at least one skill first')
      return
    }

    setIsLoadingDraft(true)
    try {
      // Prepare highlights from experience
      const highlights = experience
        .map(exp => `${exp.role} at ${exp.company}`)
        .join(', ')

      const result = await apiService.draftSummary(
        name,
        experience[0]?.role || 'Professional',
        skills,
        highlights,
        null
      )

      setSummaryDraft(result.summary)
    } catch (err) {
      alert('Error drafting summary: ' + err.message)
    }
    setIsLoadingDraft(false)
  }

  const handleApprove = () => {
    if (summaryDraft) {
      setSummary(summaryDraft, false)
      setSummaryDraft(null)
    }
  }

  const handleReject = () => {
    setSummaryDraft(null)
  }

  return (
    <div>
      <h3>Professional Summary</h3>

      <button
        onClick={handleGenerateDraft}
        disabled={isLoadingDraft || !name || skills.length === 0}
        style={{ marginBottom: '1rem', backgroundColor: '#8b5cf6' }}
      >
        {isLoadingDraft ? 'Generating...' : 'Generate AI Draft'}
      </button>

      {summaryDraft && (
        <div style={{ backgroundColor: '#fef3c7', padding: '1rem', marginBottom: '1rem', borderRadius: '4px' }}>
          <strong>AI Draft (edit before saving):</strong>
          <textarea
            value={summaryDraft}
            onChange={(e) => setSummaryDraft(e.target.value)}
            rows={4}
            style={{ marginTop: '0.5rem', width: '100%' }}
          />
          <div style={{ marginTop: '0.5rem', display: 'flex', gap: '0.5rem' }}>
            <button onClick={handleApprove} style={{ backgroundColor: '#10b981' }}>
              Approve
            </button>
            <button onClick={handleReject} style={{ backgroundColor: '#ef4444' }}>
              Reject
            </button>
          </div>
        </div>
      )}
    </div>
  )
}
