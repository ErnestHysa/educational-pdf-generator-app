import os
import json
import requests
import tempfile
import subprocess
from datetime import datetime
from openai import OpenAI

class AdvancedContentGenerator:
    def __init__(self):
        self.client = OpenAI()  # Uses environment variable OPENAI_API_KEY
        self.temp_dirs = {}
    
    def generate_comprehensive_lesson(self, lesson_data, lesson_id, progress_callback=None):
        """Generate a comprehensive lesson with research, images, and activities"""
        try:
            # Create working directory
            temp_dir = tempfile.mkdtemp(prefix=f'lesson_{lesson_id}_')
            self.temp_dirs[lesson_id] = temp_dir
            
            # Step 1: Research the topic
            if progress_callback:
                progress_callback(0, "Researching Topic")
            
            research_data = self.research_topic(lesson_data['topic'])
            
            # Step 2: Collect visual assets
            if progress_callback:
                progress_callback(1, "Collecting Visual Assets")
            
            images = self.collect_images(lesson_data['topic'], temp_dir)
            
            # Step 3: Structure content
            if progress_callback:
                progress_callback(2, "Structuring Content")
            
            structured_content = self.structure_educational_content(
                lesson_data, research_data
            )
            
            # Step 4: Create interactive activities
            if progress_callback:
                progress_callback(3, "Creating Interactive Activities")
            
            activities = self.generate_interactive_activities(
                lesson_data, structured_content
            )
            
            # Step 5: Optimize for special needs
            if progress_callback:
                progress_callback(4, "Optimizing for Special Needs")
            
            optimized_content = self.optimize_for_special_needs(
                structured_content, activities, lesson_data.get('specialNeeds', [])
            )
            
            # Step 6: Generate final markdown
            if progress_callback:
                progress_callback(5, "Generating PDF")
            
            markdown_content = self.create_comprehensive_markdown(
                lesson_data, optimized_content, activities, images
            )
            
            return markdown_content, temp_dir
            
        except Exception as e:
            raise Exception(f"Content generation failed: {str(e)}")
    
    def research_topic(self, topic):
        """Research the topic using AI to gather comprehensive information"""
        try:
            research_prompt = f"""
            Research the topic "{topic}" and provide comprehensive educational information suitable for children. Include:
            
            1. Basic definition and overview
            2. Key facts and interesting information
            3. Location/geography (if applicable)
            4. Size comparisons and measurements
            5. Important features or characteristics
            6. Animals, plants, or components (if applicable)
            7. Conservation or environmental aspects
            8. Fun and engaging facts for children
            9. Why it's important to learn about
            10. Simple scientific explanations
            
            Format the response as structured information that can be used to create an educational lesson.
            """
            
            response = self.client.chat.completions.create(
                model="gpt-4.1-mini",
                messages=[
                    {"role": "system", "content": "You are an educational content researcher specializing in creating engaging, factual content for children with special educational needs."},
                    {"role": "user", "content": research_prompt}
                ],
                max_tokens=2000,
                temperature=0.7
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            # Fallback research data
            return f"""
            {topic} is a fascinating subject that offers many learning opportunities for children.
            
            Key Facts:
            • {topic} is an important topic in education
            • It helps children understand the world around them
            • There are many interesting aspects to explore
            • Learning about {topic} develops critical thinking skills
            
            Educational Value:
            • Encourages curiosity and exploration
            • Builds knowledge and understanding
            • Develops observation skills
            • Promotes environmental awareness (if applicable)
            """
    
    def collect_images(self, topic, temp_dir):
        """Simulate image collection - in a real implementation, this would search and download images"""
        try:
            # Create an images directory
            images_dir = os.path.join(temp_dir, 'images')
            os.makedirs(images_dir, exist_ok=True)
            
            # In a real implementation, this would:
            # 1. Search for relevant images using search APIs
            # 2. Download and save images to the images directory
            # 3. Return paths to the downloaded images
            
            # For now, return placeholder image references
            return {
                'title_image': f'images/{topic.lower().replace(" ", "_")}_title.jpg',
                'fact_images': [
                    f'images/{topic.lower().replace(" ", "_")}_fact1.jpg',
                    f'images/{topic.lower().replace(" ", "_")}_fact2.jpg'
                ],
                'activity_images': [
                    f'images/{topic.lower().replace(" ", "_")}_activity.jpg'
                ],
                'coloring_pages': [
                    f'images/{topic.lower().replace(" ", "_")}_coloring.jpg'
                ]
            }
            
        except Exception as e:
            return {}
    
    def structure_educational_content(self, lesson_data, research_data):
        """Structure the educational content based on age group and learning objectives"""
        try:
            structure_prompt = f"""
            Based on this research data about "{lesson_data['topic']}":
            
            {research_data}
            
            Create a structured educational lesson for children aged {lesson_data['ageGroup']} years.
            
            Key points to cover: {lesson_data.get('keyPoints', 'General information')}
            Learning objectives: {lesson_data.get('learningObjectives', 'Understanding the topic')}
            
            Structure the content into:
            1. Introduction (engaging hook for children)
            2. Main facts (3-5 key facts appropriate for the age group)
            3. Detailed sections (2-3 main topics to explore)
            4. Fun facts and interesting information
            5. Why it's important to learn about this topic
            6. Connection to children's lives
            
            Use simple language, short sentences, and engaging descriptions suitable for the specified age group.
            """
            
            response = self.client.chat.completions.create(
                model="gpt-4.1-mini",
                messages=[
                    {"role": "system", "content": "You are an educational content specialist who creates engaging, age-appropriate lessons for children with special educational needs."},
                    {"role": "user", "content": structure_prompt}
                ],
                max_tokens=1500,
                temperature=0.7
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            # Fallback structured content
            return f"""
            Introduction:
            Welcome to an exciting adventure learning about {lesson_data['topic']}!
            
            Main Facts:
            • {lesson_data['topic']} is amazing and interesting
            • There are many cool things to discover
            • Learning about it helps us understand our world
            
            Why It's Important:
            Learning about {lesson_data['topic']} helps us become smarter and more curious about the world around us.
            """
    
    def generate_interactive_activities(self, lesson_data, content):
        """Generate interactive activities based on selected activity types"""
        activities = {}
        activity_types = lesson_data.get('activityTypes', [])
        topic = lesson_data['topic']
        
        try:
            if 'quizzes' in activity_types:
                activities['quiz'] = self.generate_quiz_questions(topic, content)
            
            if 'matching' in activity_types:
                activities['matching'] = self.generate_matching_activity(topic, content)
            
            if 'riddles' in activity_types:
                activities['riddles'] = self.generate_riddles(topic, content)
            
            if 'fillBlanks' in activity_types:
                activities['fill_blanks'] = self.generate_fill_blanks(topic, content)
            
            if 'wordSearch' in activity_types:
                activities['word_search'] = self.generate_word_search_words(topic)
            
            return activities
            
        except Exception as e:
            return {'error': f"Activity generation failed: {str(e)}"}
    
    def generate_quiz_questions(self, topic, content):
        """Generate quiz questions based on the topic and content"""
        try:
            quiz_prompt = f"""
            Based on this content about {topic}:
            
            {content[:500]}...
            
            Create 5 simple true/false questions suitable for children. Make them engaging and educational.
            Format as a list with clear questions and answers.
            """
            
            response = self.client.chat.completions.create(
                model="gpt-4.1-mini",
                messages=[
                    {"role": "system", "content": "Create simple, engaging quiz questions for children."},
                    {"role": "user", "content": quiz_prompt}
                ],
                max_tokens=500,
                temperature=0.7
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            return [
                f"{topic} is an interesting subject to learn about. (True)",
                f"Learning about {topic} is boring. (False)",
                f"There are many facts to discover about {topic}. (True)"
            ]
    
    def generate_matching_activity(self, topic, content):
        """Generate matching pairs for the topic"""
        return f"Match these items related to {topic}:\n• Item 1 → Description A\n• Item 2 → Description B\n• Item 3 → Description C"
    
    def generate_riddles(self, topic, content):
        """Generate riddles about the topic"""
        return [
            f"I am the topic you're learning about today. What am I? Answer: {topic}!",
            "I make learning fun and interactive. What am I? Answer: Educational activities!"
        ]
    
    def generate_fill_blanks(self, topic, content):
        """Generate fill-in-the-blank exercises"""
        return [
            f"Today we are learning about _______. (Answer: {topic})",
            "Interactive activities make learning more _______. (Answer: fun)",
            f"The most interesting thing about {topic} is _______."
        ]
    
    def generate_word_search_words(self, topic):
        """Generate words for word search puzzle"""
        words = [topic.upper().replace(' ', '')]
        # Add related words based on topic
        words.extend(['LEARN', 'FUN', 'FACTS', 'EXPLORE', 'DISCOVER'])
        return words
    
    def optimize_for_special_needs(self, content, activities, special_needs):
        """Optimize content and activities for specified special needs"""
        optimizations = []
        
        if 'adhd' in special_needs:
            optimizations.extend([
                "• Clear, short sections with visual breaks",
                "• Frequent interactive elements",
                "• Bold headings and key information",
                "• Movement-based activities included"
            ])
        
        if 'autism' in special_needs:
            optimizations.extend([
                "• Predictable structure and routine",
                "• Visual supports and clear instructions",
                "• Sensory-friendly design elements",
                "• Social stories and examples"
            ])
        
        if 'sen' in special_needs:
            optimizations.extend([
                "• Multiple learning modalities",
                "• Scaffolded learning approach",
                "• Positive reinforcement built-in",
                "• Accessible language and concepts"
            ])
        
        return {
            'content': content,
            'activities': activities,
            'optimizations': optimizations
        }
    
    def create_comprehensive_markdown(self, lesson_data, content_data, activities, images):
        """Create comprehensive markdown content for the lesson"""
        topic = lesson_data['topic']
        age_group = lesson_data['ageGroup']
        
        markdown = f"""# {topic} - Interactive Learning Adventure!

## Welcome, Young Explorers!

Get ready for an exciting journey to learn all about **{topic}**! This lesson is specially designed for children aged {age_group} years.

---

## Educational Content

{content_data.get('content', content_data) if isinstance(content_data, dict) else content_data}

---

## Interactive Activities

Let's make learning fun with these engaging activities!

"""
        
        # Add activities
        if 'quiz' in activities:
            markdown += f"""
### Quick Quiz: True or False?

{activities['quiz']}

---
"""
        
        if 'matching' in activities:
            markdown += f"""
### Matching Activity

{activities['matching']}

---
"""
        
        if 'riddles' in activities:
            markdown += f"""
### Fun Riddles

Can you solve these riddles about {topic}?

"""
            for riddle in activities.get('riddles', []):
                markdown += f"{riddle}\n\n"
            markdown += "---\n"
        
        if 'fill_blanks' in activities:
            markdown += f"""
### Fill in the Blanks

Complete these sentences:

"""
            for blank in activities.get('fill_blanks', []):
                markdown += f"{blank}\n\n"
            markdown += "---\n"
        
        if 'word_search' in activities:
            markdown += f"""
### Word Search Challenge

Find these words hidden in the puzzle: {', '.join(activities.get('word_search', []))}

[Word search puzzle would be generated here]

---
"""
        
        # Add coloring and drawing activities
        if 'coloring' in lesson_data.get('activityTypes', []):
            markdown += """
### Coloring Activity

Use your favorite colors to make this picture beautiful! Remember to stay inside the lines and use bright, cheerful colors.

[Coloring page would be inserted here]

---
"""
        
        if 'drawing' in lesson_data.get('activityTypes', []):
            markdown += f"""
### Draw Your Own

Use this space to draw your own picture related to {topic}. Be creative and add lots of details!

[Drawing space would be provided here]

---
"""
        
        # Add special needs optimizations
        if isinstance(content_data, dict) and 'optimizations' in content_data:
            markdown += f"""
## Special Learning Support

This lesson includes these helpful features:

{chr(10).join(content_data['optimizations'])}

---
"""
        
        markdown += f"""
## Congratulations!

Great job learning about {topic}! You've discovered so many interesting facts and completed fun activities.

### What You've Accomplished:
• Learned key facts about {topic}
• Completed interactive activities
• Developed new knowledge and skills
• Had fun while learning!

### Keep Exploring:
• Share what you've learned with others
• Ask questions about things that interest you
• Look for {topic} in books, videos, or real life
• Remember that learning is always an adventure!

---

**Created with Educational PDF Generator**
*Empowering inclusive education through AI*

Generated on: {datetime.now().strftime('%B %d, %Y')}
"""
        
        return markdown
