import { useState } from 'react'
import { Button } from '@/components/ui/button.jsx'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card.jsx'
import { Badge } from '@/components/ui/badge.jsx'
import { Download, Eye, RefreshCw, CheckCircle, FileText, Image, Puzzle } from 'lucide-react'

/**
 * A component to display the results of a generated lesson.
 *
 * This component shows a summary of the generated lesson, including its topic,
 * special needs optimizations, and included activities. It also provides
 * buttons for downloading, previewing, or starting a new lesson.
 *
 * @param {object} props - The component's props.
 * @param {object} props.lessonData - The data for the generated lesson.
 * @param {function} props.onDownload - The function to call when the download button is clicked.
 * @param {function} props.onStartNew - The function to call when the "start new" button is clicked.
 * @param {function} props.onPreview - The function to call when the preview button is clicked.
 * @returns {JSX.Element} The rendered component.
 */
export default function LessonResult({ lessonData, onDownload, onStartNew, onPreview }) {
  const [isDownloading, setIsDownloading] = useState(false)

  const handleDownload = async () => {
    setIsDownloading(true)
    try {
      await onDownload(lessonData.id)
    } finally {
      setIsDownloading(false)
    }
  }

  const formatSpecialNeeds = (needs) => {
    const needsMap = {
      'adhd': 'ADHD',
      'autism': 'Autism',
      'sen': 'SEN',
      'dyslexia': 'Dyslexia',
      'visual': 'Visual Impairment',
      'hearing': 'Hearing Impairment'
    }
    return needs.map(need => needsMap[need] || need)
  }

  const formatActivities = (activities) => {
    const activityMap = {
      'quizzes': 'Quizzes',
      'matching': 'Matching Games',
      'riddles': 'Riddles',
      'mazes': 'Mazes',
      'spotDifference': 'Spot the Difference',
      'wordSearch': 'Word Search',
      'coloring': 'Coloring Pages',
      'drawing': 'Drawing Activities',
      'fillBlanks': 'Fill in the Blanks'
    }
    return activities.map(activity => activityMap[activity] || activity)
  }

  return (
    <Card className="w-full max-w-4xl mx-auto">
      <CardHeader className="text-center">
        <div className="flex items-center justify-center gap-2 mb-2">
          <CheckCircle className="h-8 w-8 text-green-600" />
          <CardTitle className="text-2xl text-green-600">Lesson Generated Successfully!</CardTitle>
        </div>
        <CardDescription>
          Your interactive educational lesson is ready for download
        </CardDescription>
      </CardHeader>
      <CardContent className="space-y-6">
        {/* Lesson Summary */}
        <div className="bg-muted/50 rounded-lg p-4 space-y-3">
          <h3 className="font-semibold text-lg flex items-center gap-2">
            <FileText className="h-5 w-5" />
            Lesson Summary
          </h3>
          
          <div className="grid md:grid-cols-2 gap-4">
            <div>
              <p className="font-medium">Topic:</p>
              <p className="text-muted-foreground">{lessonData.topic}</p>
            </div>
            <div>
              <p className="font-medium">Age Group:</p>
              <p className="text-muted-foreground">{lessonData.ageGroup} years</p>
            </div>
          </div>
          
          {lessonData.specialNeeds && lessonData.specialNeeds.length > 0 && (
            <div>
              <p className="font-medium mb-2">Special Educational Needs:</p>
              <div className="flex flex-wrap gap-2">
                {formatSpecialNeeds(lessonData.specialNeeds).map((need, index) => (
                  <Badge key={index} variant="secondary">{need}</Badge>
                ))}
              </div>
            </div>
          )}
          
          {lessonData.activityTypes && lessonData.activityTypes.length > 0 && (
            <div>
              <p className="font-medium mb-2">Interactive Activities:</p>
              <div className="flex flex-wrap gap-2">
                {formatActivities(lessonData.activityTypes).map((activity, index) => (
                  <Badge key={index} variant="outline">{activity}</Badge>
                ))}
              </div>
            </div>
          )}
        </div>

        {/* Lesson Features */}
        <div className="grid md:grid-cols-3 gap-4">
          <div className="text-center p-4 bg-blue-50 dark:bg-blue-950/20 rounded-lg">
            <Image className="h-8 w-8 text-blue-600 mx-auto mb-2" />
            <p className="font-medium">Visual Content</p>
            <p className="text-sm text-muted-foreground">Colorful images and illustrations</p>
          </div>
          <div className="text-center p-4 bg-green-50 dark:bg-green-950/20 rounded-lg">
            <Puzzle className="h-8 w-8 text-green-600 mx-auto mb-2" />
            <p className="font-medium">Interactive Activities</p>
            <p className="text-sm text-muted-foreground">Engaging games and puzzles</p>
          </div>
          <div className="text-center p-4 bg-purple-50 dark:bg-purple-950/20 rounded-lg">
            <CheckCircle className="h-8 w-8 text-purple-600 mx-auto mb-2" />
            <p className="font-medium">SEN Optimized</p>
            <p className="text-sm text-muted-foreground">Tailored for special needs</p>
          </div>
        </div>

        {/* Action Buttons */}
        <div className="flex flex-col sm:flex-row gap-3">
          <Button 
            onClick={handleDownload}
            disabled={isDownloading}
            className="flex-1 h-12"
          >
            {isDownloading ? (
              <>
                <div className="animate-spin rounded-full h-5 w-5 border-b-2 border-white mr-2"></div>
                Downloading...
              </>
            ) : (
              <>
                <Download className="h-5 w-5 mr-2" />
                Download PDF Lesson
              </>
            )}
          </Button>
          
          <Button 
            variant="outline" 
            onClick={() => onPreview(lessonData.id)}
            className="flex-1 h-12"
          >
            <Eye className="h-5 w-5 mr-2" />
            Preview Lesson
          </Button>
          
          <Button 
            variant="secondary" 
            onClick={onStartNew}
            className="flex-1 h-12"
          >
            <RefreshCw className="h-5 w-5 mr-2" />
            Create New Lesson
          </Button>
        </div>

        {/* Additional Info */}
        <div className="text-center text-sm text-muted-foreground bg-muted/30 rounded-lg p-3">
          <p>Your lesson includes multiple pages with interactive activities, colorful images, and educational content specifically designed for children with special educational needs.</p>
        </div>
      </CardContent>
    </Card>
  )
}
