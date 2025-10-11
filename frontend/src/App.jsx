import { useState } from 'react'
import LessonForm from './components/LessonForm.jsx'
import ProgressIndicator from './components/ProgressIndicator.jsx'
import LessonResult from './components/LessonResult.jsx'
import { GraduationCap, Heart, Sparkles } from 'lucide-react'
import './App.css'

function App() {
  const [currentView, setCurrentView] = useState('form') // 'form', 'generating', 'result'
  const [currentStep, setCurrentStep] = useState(0)
  const [generatedLesson, setGeneratedLesson] = useState(null)

  const generationSteps = [
    {
      title: "Researching Topic",
      description: "Gathering comprehensive information about your chosen topic"
    },
    {
      title: "Collecting Visual Assets",
      description: "Finding engaging images and illustrations for the lesson"
    },
    {
      title: "Structuring Content",
      description: "Organizing information for optimal learning experience"
    },
    {
      title: "Creating Interactive Activities",
      description: "Generating quizzes, puzzles, and engaging exercises"
    },
    {
      title: "Optimizing for Special Needs",
      description: "Tailoring content for ADHD, autism, and SEN requirements"
    },
    {
      title: "Generating PDF",
      description: "Creating your beautiful, interactive lesson document"
    }
  ]

  const handleFormSubmit = async (formData) => {
    setCurrentView('generating')
    setCurrentStep(0)

    try {
      // Start lesson generation
      const response = await fetch('/api/generate-lesson', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(formData),
      })

      if (!response.ok) {
        throw new Error('Failed to start lesson generation')
      }

      const { lesson_id } = await response.json()

      // Poll for progress
      const pollProgress = async () => {
        try {
          const progressResponse = await fetch(`/api/lesson-status/${lesson_id}`)
          if (!progressResponse.ok) {
            throw new Error('Failed to get lesson status')
          }

          const progress = await progressResponse.json()
          setCurrentStep(progress.current_step)

          if (progress.status === 'completed') {
            // Lesson is ready
            const lessonData = {
              id: lesson_id,
              ...formData,
              generatedAt: progress.created_at,
              pageCount: 18,
              activityCount: formData.activityTypes?.length * 2 || 6
            }
            setGeneratedLesson(lessonData)
            setCurrentView('result')
          } else if (progress.status === 'error') {
            throw new Error(progress.error || 'Lesson generation failed')
          } else {
            // Continue polling
            setTimeout(pollProgress, 2000)
          }
        } catch (error) {
          console.error('Error polling progress:', error)
          alert('Error generating lesson: ' + error.message)
          setCurrentView('form')
        }
      }

      // Start polling
      setTimeout(pollProgress, 1000)

    } catch (error) {
      console.error('Error starting lesson generation:', error)
      alert('Error starting lesson generation: ' + error.message)
      setCurrentView('form')
    }
  }

  const handleDownload = async (lessonId) => {
    try {
      const response = await fetch(`/api/download/${lessonId}`)
      if (!response.ok) {
        throw new Error('Failed to download lesson')
      }

      // Create blob and download
      const blob = await response.blob()
      const url = window.URL.createObjectURL(blob)
      const a = document.createElement('a')
      a.style.display = 'none'
      a.href = url
      a.download = `${generatedLesson.topic.replace(/\s+/g, '_')}_lesson.pdf`
      document.body.appendChild(a)
      a.click()
      window.URL.revokeObjectURL(url)
      document.body.removeChild(a)
    } catch (error) {
      console.error('Error downloading lesson:', error)
      alert('Error downloading lesson: ' + error.message)
    }
  }

  const handlePreview = async (lessonId) => {
    try {
      const response = await fetch(`/api/preview/${lessonId}`)
      if (!response.ok) {
        throw new Error('Failed to get preview')
      }

      const previewData = await response.json()
      alert(`Preview:\nTopic: ${previewData.topic}\nPages: ${previewData.page_count}\nActivities: ${previewData.activity_count}`)
    } catch (error) {
      console.error('Error getting preview:', error)
      alert('Error getting preview: ' + error.message)
    }
  }

  const handleStartNew = () => {
    setCurrentView('form')
    setCurrentStep(0)
    setGeneratedLesson(null)
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-white to-purple-50 dark:from-gray-900 dark:via-gray-800 dark:to-gray-900">
      {/* Header */}
      <header className="bg-white/80 dark:bg-gray-900/80 backdrop-blur-sm border-b sticky top-0 z-10">
        <div className="container mx-auto px-4 py-4">
          <div className="flex items-center justify-center gap-3">
            <div className="flex items-center gap-2">
              <GraduationCap className="h-8 w-8 text-blue-600" />
              <h1 className="text-2xl font-bold bg-gradient-to-r from-blue-600 to-purple-600 bg-clip-text text-transparent">
                Educational PDF Generator
              </h1>
            </div>
          </div>
          <p className="text-center text-muted-foreground mt-2">
            Create engaging, interactive lessons for children with special educational needs
          </p>
        </div>
      </header>

      {/* Main Content */}
      <main className="container mx-auto px-4 py-8">
        {currentView === 'form' && (
          <div className="space-y-8">
            {/* Hero Section */}
            <div className="text-center space-y-4 mb-8">
              <h2 className="text-3xl font-bold">Transform Learning with AI</h2>
              <p className="text-lg text-muted-foreground max-w-2xl mx-auto">
                Generate beautiful, interactive PDF lessons tailored specifically for children with ADHD, autism, and special educational needs
              </p>
              
              <div className="flex justify-center gap-8 mt-6">
                <div className="flex items-center gap-2 text-sm">
                  <Heart className="h-5 w-5 text-red-500" />
                  <span>SEN Optimized</span>
                </div>
                <div className="flex items-center gap-2 text-sm">
                  <Sparkles className="h-5 w-5 text-yellow-500" />
                  <span>Interactive Activities</span>
                </div>
                <div className="flex items-center gap-2 text-sm">
                  <GraduationCap className="h-5 w-5 text-blue-500" />
                  <span>Educational Content</span>
                </div>
              </div>
            </div>

            <LessonForm onSubmit={handleFormSubmit} isGenerating={false} />
          </div>
        )}

        {currentView === 'generating' && (
          <ProgressIndicator currentStep={currentStep} steps={generationSteps} />
        )}

        {currentView === 'result' && generatedLesson && (
          <LessonResult 
            lessonData={generatedLesson}
            onDownload={handleDownload}
            onPreview={handlePreview}
            onStartNew={handleStartNew}
          />
        )}
      </main>

      {/* Footer */}
      <footer className="bg-white/50 dark:bg-gray-900/50 border-t mt-16">
        <div className="container mx-auto px-4 py-6 text-center text-sm text-muted-foreground">
          <p>Educational PDF Generator - Empowering inclusive education through AI</p>
        </div>
      </footer>
    </div>
  )
}

export default App
