"""
API routes for lesson generation and management.

This blueprint handles the entire lifecycle of creating educational lessons,
from initiating the generation process to tracking its status and allowing
downloads. It uses a background thread to handle the long-running task of
content creation, ensuring the API remains responsive.
"""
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
    """
    Starts the asynchronous lesson generation process.

    This endpoint accepts lesson parameters via a POST request and kicks off
    a background thread to generate the lesson content and PDF. It immediately
    returns a lesson ID that can be used to poll for the generation status.

    Returns:
        A JSON response containing the lesson_id and a 202 Accepted status
        code, indicating that the process has been started. Returns a 400
        or 500 error if the request is invalid or an error occurs.
    """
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
    """
    Retrieves the status of a lesson generation process.

    This endpoint is used to poll for the progress of a lesson generation
    task. It returns the current status, including the current step and any
    errors that may have occurred.

    Args:
        lesson_id (str): The unique identifier for the lesson.

    Returns:
        A JSON response with the current progress of the lesson generation.
        Returns a 404 error if the lesson_id is not found.
    """
    try:
        if lesson_id not in lesson_progress:
            return jsonify({'error': 'Lesson not found'}), 404
        
        progress = lesson_progress[lesson_id]
        
        return jsonify(progress), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@lesson_bp.route('/download/<lesson_id>', methods=['GET'])
def download_lesson(lesson_id):
    """
    Downloads the generated PDF for a completed lesson.

    This endpoint provides access to the final PDF file. It returns the
    file as an attachment, prompting the user to download it.

    Args:
        lesson_id (str): The unique identifier for the lesson.

    Returns:
        A PDF file as an attachment. Returns a 404 error if the lesson is
        not found, a 400 error if the lesson is not yet complete, or a 500
        error if the file is missing or generation failed.
    """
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
    """
    Retrieves preview data for a completed lesson.

    This endpoint returns a JSON summary of the lesson's metadata, such as
    the topic, page count, and activity types, without requiring a full
    download of the PDF.

    Args:
        lesson_id (str): The unique identifier for the lesson.

    Returns:
        A JSON response with the lesson's preview data. Returns a 404 error
        if the lesson is not found or a 400 error if it's not yet complete.
    """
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
    """
    Converts a Markdown string to a PDF file.

    This helper function takes Markdown content, writes it to a temporary file,
    and then uses an external tool (`manus-md-to-pdf`) to perform the
    conversion.

    Args:
        markdown_content (str): The Markdown content to be converted.
        temp_dir (str): The temporary directory to write the files to.
        lesson_id (str): The unique ID of the lesson, used for naming files.

    Returns:
        str: The file path to the generated PDF.

    Raises:
        Exception: If the PDF conversion fails for any reason.
    """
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


