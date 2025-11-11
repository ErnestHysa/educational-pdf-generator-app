import { useState } from 'react'
import { Button } from '@/components/ui/button.jsx'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card.jsx'
import { Input } from '@/components/ui/input.jsx'
import { Label } from '@/components/ui/label.jsx'
import { Textarea } from '@/components/ui/textarea.jsx'
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select.jsx'
import { Checkbox } from '@/components/ui/checkbox.jsx'
import { BookOpen, Users, Target, Sparkles } from 'lucide-react'

/**
 * A form for creating a new educational lesson.
 *
 * This component renders a form with fields for the lesson's topic, age group,
 * special needs, and other parameters. It handles form state and calls the
 * `onSubmit` function when the form is submitted.
 *
 * @param {object} props - The component's props.
 * @param {function} props.onSubmit - The function to call when the form is submitted.
 * @param {boolean} props.isGenerating - A flag to indicate if a lesson is currently being generated.
 * @returns {JSX.Element} The rendered form component.
 */
export default function LessonForm({ onSubmit, isGenerating }) {
  const [formData, setFormData] = useState({
    topic: '',
    ageGroup: '',
    keyPoints: '',
    specialNeeds: [],
    activityTypes: [],
    learningObjectives: ''
  })

  const specialNeedsOptions = [
    { id: 'adhd', label: 'ADHD' },
    { id: 'autism', label: 'Autism' },
    { id: 'sen', label: 'Special Educational Needs (SEN)' },
    { id: 'dyslexia', label: 'Dyslexia' },
    { id: 'visual', label: 'Visual Impairment' },
    { id: 'hearing', label: 'Hearing Impairment' }
  ]

  const activityOptions = [
    { id: 'quizzes', label: 'Quizzes & True/False' },
    { id: 'matching', label: 'Matching Games' },
    { id: 'riddles', label: 'Riddles' },
    { id: 'mazes', label: 'Mazes' },
    { id: 'spotDifference', label: 'Spot the Difference' },
    { id: 'wordSearch', label: 'Word Search' },
    { id: 'coloring', label: 'Coloring Pages' },
    { id: 'drawing', label: 'Drawing Activities' },
    { id: 'fillBlanks', label: 'Fill in the Blanks' }
  ]

  const handleSpecialNeedsChange = (needId, checked) => {
    setFormData(prev => ({
      ...prev,
      specialNeeds: checked 
        ? [...prev.specialNeeds, needId]
        : prev.specialNeeds.filter(id => id !== needId)
    }))
  }

  const handleActivityChange = (activityId, checked) => {
    setFormData(prev => ({
      ...prev,
      activityTypes: checked 
        ? [...prev.activityTypes, activityId]
        : prev.activityTypes.filter(id => id !== activityId)
    }))
  }

  const handleSubmit = (e) => {
    e.preventDefault()
    onSubmit(formData)
  }

  return (
    <Card className="w-full max-w-4xl mx-auto">
      <CardHeader className="text-center">
        <CardTitle className="flex items-center justify-center gap-2 text-2xl">
          <BookOpen className="h-6 w-6 text-blue-600" />
          Create Your Educational Lesson
        </CardTitle>
        <CardDescription>
          Generate engaging, interactive PDF lessons tailored for children with special educational needs
        </CardDescription>
      </CardHeader>
      <CardContent>
        <form onSubmit={handleSubmit} className="space-y-6">
          {/* Topic Section */}
          <div className="space-y-4">
            <div className="flex items-center gap-2">
              <Target className="h-5 w-5 text-green-600" />
              <Label className="text-lg font-semibold">Topic & Content</Label>
            </div>
            
            <div className="grid gap-4">
              <div>
                <Label htmlFor="topic">Main Topic *</Label>
                <Input
                  id="topic"
                  placeholder="e.g., Great Barrier Reef, Solar System, Ancient Egypt"
                  value={formData.topic}
                  onChange={(e) => setFormData(prev => ({ ...prev, topic: e.target.value }))}
                  required
                  className="mt-1"
                />
              </div>
              
              <div>
                <Label htmlFor="keyPoints">Key Points to Cover</Label>
                <Textarea
                  id="keyPoints"
                  placeholder="e.g., Location, size comparison to Great Wall of China, visible from space, marine animals, conservation"
                  value={formData.keyPoints}
                  onChange={(e) => setFormData(prev => ({ ...prev, keyPoints: e.target.value }))}
                  className="mt-1"
                  rows={3}
                />
              </div>
              
              <div>
                <Label htmlFor="learningObjectives">Learning Objectives</Label>
                <Textarea
                  id="learningObjectives"
                  placeholder="e.g., Students will be able to identify the location of the Great Barrier Reef, understand its importance, recognize different marine animals"
                  value={formData.learningObjectives}
                  onChange={(e) => setFormData(prev => ({ ...prev, learningObjectives: e.target.value }))}
                  className="mt-1"
                  rows={2}
                />
              </div>
            </div>
          </div>

          {/* Age Group Section */}
          <div className="space-y-4">
            <div className="flex items-center gap-2">
              <Users className="h-5 w-5 text-purple-600" />
              <Label className="text-lg font-semibold">Target Audience</Label>
            </div>
            
            <div>
              <Label htmlFor="ageGroup">Age Group *</Label>
              <Select value={formData.ageGroup} onValueChange={(value) => setFormData(prev => ({ ...prev, ageGroup: value }))}>
                <SelectTrigger className="mt-1">
                  <SelectValue placeholder="Select age group" />
                </SelectTrigger>
                <SelectContent>
                  <SelectItem value="4-6">4-6 years (Early Years)</SelectItem>
                  <SelectItem value="6-8">6-8 years (Key Stage 1)</SelectItem>
                  <SelectItem value="8-10">8-10 years (Year 3-4)</SelectItem>
                  <SelectItem value="10-12">10-12 years (Year 5-6)</SelectItem>
                  <SelectItem value="12-14">12-14 years (Key Stage 3)</SelectItem>
                </SelectContent>
              </Select>
            </div>
          </div>

          {/* Special Needs Section */}
          <div className="space-y-4">
            <div className="flex items-center gap-2">
              <Sparkles className="h-5 w-5 text-orange-600" />
              <Label className="text-lg font-semibold">Special Educational Needs</Label>
            </div>
            
            <div className="grid grid-cols-2 md:grid-cols-3 gap-3">
              {specialNeedsOptions.map((option) => (
                <div key={option.id} className="flex items-center space-x-2">
                  <Checkbox
                    id={option.id}
                    checked={formData.specialNeeds.includes(option.id)}
                    onCheckedChange={(checked) => handleSpecialNeedsChange(option.id, checked)}
                  />
                  <Label htmlFor={option.id} className="text-sm font-normal">
                    {option.label}
                  </Label>
                </div>
              ))}
            </div>
          </div>

          {/* Activity Types Section */}
          <div className="space-y-4">
            <Label className="text-lg font-semibold">Interactive Activities</Label>
            <div className="grid grid-cols-2 md:grid-cols-3 gap-3">
              {activityOptions.map((option) => (
                <div key={option.id} className="flex items-center space-x-2">
                  <Checkbox
                    id={option.id}
                    checked={formData.activityTypes.includes(option.id)}
                    onCheckedChange={(checked) => handleActivityChange(option.id, checked)}
                  />
                  <Label htmlFor={option.id} className="text-sm font-normal">
                    {option.label}
                  </Label>
                </div>
              ))}
            </div>
          </div>

          <Button 
            type="submit" 
            className="w-full h-12 text-lg"
            disabled={isGenerating || !formData.topic || !formData.ageGroup}
          >
            {isGenerating ? (
              <>
                <div className="animate-spin rounded-full h-5 w-5 border-b-2 border-white mr-2"></div>
                Generating Your Lesson...
              </>
            ) : (
              <>
                <BookOpen className="h-5 w-5 mr-2" />
                Generate Interactive Lesson
              </>
            )}
          </Button>
        </form>
      </CardContent>
    </Card>
  )
}
