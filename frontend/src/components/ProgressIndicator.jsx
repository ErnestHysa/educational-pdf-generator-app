import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card.jsx'
import { Progress } from '@/components/ui/progress.jsx'
import { CheckCircle, Circle, Loader2 } from 'lucide-react'

/**
 * A component to display the progress of a lesson generation.
 *
 * This component shows a progress bar and a list of steps, indicating
 * which step is currently being processed.
 *
 * @param {object} props - The component's props.
 * @param {number} props.currentStep - The index of the current step.
 * @param {Array<object>} props.steps - An array of step objects, each with a 'title' and 'description'.
 * @returns {JSX.Element} The rendered component.
 */
export default function ProgressIndicator({ currentStep, steps }) {
  const getStepIcon = (stepIndex, currentStepIndex) => {
    if (stepIndex < currentStepIndex) {
      return <CheckCircle className="h-5 w-5 text-green-600" />
    } else if (stepIndex === currentStepIndex) {
      return <Loader2 className="h-5 w-5 text-blue-600 animate-spin" />
    } else {
      return <Circle className="h-5 w-5 text-gray-400" />
    }
  }

  const progressPercentage = ((currentStep + 1) / steps.length) * 100

  return (
    <Card className="w-full max-w-4xl mx-auto">
      <CardHeader>
        <CardTitle className="text-center">Generating Your Lesson</CardTitle>
      </CardHeader>
      <CardContent className="space-y-6">
        <Progress value={progressPercentage} className="w-full h-3" />
        
        <div className="space-y-4">
          {steps.map((step, index) => (
            <div key={index} className="flex items-center gap-3">
              {getStepIcon(index, currentStep)}
              <div className="flex-1">
                <p className={`font-medium ${
                  index <= currentStep ? 'text-foreground' : 'text-muted-foreground'
                }`}>
                  {step.title}
                </p>
                <p className={`text-sm ${
                  index <= currentStep ? 'text-muted-foreground' : 'text-muted-foreground/60'
                }`}>
                  {step.description}
                </p>
              </div>
            </div>
          ))}
        </div>
        
        <div className="text-center text-sm text-muted-foreground">
          Step {currentStep + 1} of {steps.length}
        </div>
      </CardContent>
    </Card>
  )
}
