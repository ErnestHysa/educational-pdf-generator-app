from flask import Blueprint, request, jsonify, send_file
import os
import json
import time
import uuid
from datetime import datetime
import tempfile
import shutil
import subprocess
import threading
from src.content_generator import AdvancedContentGenerator

lesson_bp = Blueprint('lesson', __name__)

# Store for tracking lesson generation progress
lesson_progress = {}
content_generator = AdvancedContentGenerator()

@lesson_bp.route('/generate-lesson', methods=['POST'])
def generate_lesson():
    """Start lesson generation process"""
    try:
        data = request.get_json()
        
        # Validate required fields
        if not data.get('topic') or not data.get('ageGroup'):
            return jsonify({'error': 'Topic and age group are required'}), 400
        
        # Generate unique lesson ID
        lesson_id = str(uuid.uuid4())
        
        # Initialize progress tracking
        lesson_progress[lesson_id] = {
            'status': 'started',
            'current_step': 0,
            'total_steps': 6,
            'steps': [
                'Researching Topic',
                'Collecting Visual Assets', 
                'Structuring Content',
                'Creating Interactive Activities',
                'Optimizing for Special Needs',
                'Generating PDF'
            ],
            'data': data,
            'created_at': datetime.now().isoformat(),
            'pdf_path': None,
            'error': None
        }
        
        # Start background generation
        def generate_in_background():
            try:
                def progress_callback(step, description):
                    lesson_progress[lesson_id]['current_step'] = step
                    lesson_progress[lesson_id]['current_description'] = description
                
                # Generate comprehensive lesson content
                markdown_content, temp_dir = content_generator.generate_comprehensive_lesson(
                    data, lesson_id, progress_callback
                )
                
                # Convert to PDF
                progress_callback(5, "Generating PDF")
                pdf_path = convert_markdown_to_pdf(markdown_content, temp_dir, lesson_id)
                
                # Update progress
                lesson_progress[lesson_id]['status'] = 'completed'
                lesson_progress[lesson_id]['pdf_path'] = pdf_path
                lesson_progress[lesson_id]['current_step'] = 6
                
            except Exception as e:
                lesson_progress[lesson_id]['status'] = 'error'
                lesson_progress[lesson_id]['error'] = str(e)
        
        # Start background thread
        thread = threading.Thread(target=generate_in_background)
        thread.daemon = True
        thread.start()
        
        return jsonify({
            'lesson_id': lesson_id,
            'status': 'started',
            'message': 'Lesson generation started'
        }), 202
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@lesson_bp.route('/lesson-status/<lesson_id>', methods=['GET'])
def get_lesson_status(lesson_id):
    """Get the current status of lesson generation"""
    try:
        if lesson_id not in lesson_progress:
            return jsonify({'error': 'Lesson not found'}), 404
        
        progress = lesson_progress[lesson_id]
        
        return jsonify(progress), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@lesson_bp.route('/download/<lesson_id>', methods=['GET'])
def download_lesson(lesson_id):
    """Download the generated PDF lesson"""
    try:
        if lesson_id not in lesson_progress:
            return jsonify({'error': 'Lesson not found'}), 404
        
        progress = lesson_progress[lesson_id]
        
        if progress['status'] != 'completed':
            if progress['status'] == 'error':
                return jsonify({'error': f"Lesson generation failed: {progress.get('error', 'Unknown error')}"}), 500
            else:
                return jsonify({'error': 'Lesson not ready for download'}), 400
        
        pdf_path = progress.get('pdf_path')
        if not pdf_path or not os.path.exists(pdf_path):
            return jsonify({'error': 'PDF file not found'}), 500
        
        return send_file(
            pdf_path,
            as_attachment=True,
            download_name=f"{progress['data']['topic'].replace(' ', '_')}_lesson.pdf",
            mimetype='application/pdf'
        )
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@lesson_bp.route('/preview/<lesson_id>', methods=['GET'])
def preview_lesson(lesson_id):
    """Get preview data for the lesson"""
    try:
        if lesson_id not in lesson_progress:
            return jsonify({'error': 'Lesson not found'}), 404
        
        progress = lesson_progress[lesson_id]
        
        if progress['status'] != 'completed':
            return jsonify({'error': 'Lesson not ready for preview'}), 400
        
        # Return preview data
        preview_data = {
            'lesson_id': lesson_id,
            'topic': progress['data']['topic'],
            'age_group': progress['data']['ageGroup'],
            'special_needs': progress['data'].get('specialNeeds', []),
            'activity_types': progress['data'].get('activityTypes', []),
            'page_count': 18,  # Simulated
            'activity_count': len(progress['data'].get('activityTypes', [])) * 2,
            'generated_at': progress['created_at']
        }
        
        return jsonify(preview_data), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

def convert_markdown_to_pdf(markdown_content, temp_dir, lesson_id):
    """Convert markdown content to PDF"""
    try:
        # Write markdown to file
        markdown_path = os.path.join(temp_dir, f'lesson_{lesson_id}.md')
        with open(markdown_path, 'w', encoding='utf-8') as f:
            f.write(markdown_content)
        
        # Convert to PDF using manus-md-to-pdf
        pdf_path = os.path.join(temp_dir, f'lesson_{lesson_id}.pdf')
        
        result = subprocess.run([
            'manus-md-to-pdf', 
            markdown_path, 
            pdf_path
        ], capture_output=True, text=True, check=True)
        
        if os.path.exists(pdf_path):
            return pdf_path
        else:
            raise Exception("PDF file was not created")
            
    except subprocess.CalledProcessError as e:
        raise Exception(f"PDF conversion failed: {e.stderr}")
    except Exception as e:
        raise Exception(f"PDF generation failed: {str(e)}")


