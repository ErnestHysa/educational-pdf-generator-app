# Educational PDF Generator Application

This repository contains a full-stack application designed to generate educational PDF documents. It consists of a backend API and a frontend user interface.

## Project Structure

The project is organized into two main components:

- `backend/`: Contains the Python-based backend API, likely responsible for PDF generation logic, data processing, and serving API endpoints.
- `frontend/`: Contains the frontend application, built with modern web technologies (likely React based on the extracted files), providing a user-friendly interface for interacting with the PDF generation service.

## Features

- **Backend API**: Handles the core logic for generating educational PDFs.
- **Frontend UI**: Provides an intuitive interface for users to input data and trigger PDF generation.
- **Modular Design**: Separated backend and frontend for better maintainability and scalability.

## Setup and Installation

Follow these steps to set up and run the application locally.

### Prerequisites

- Python 3.8+ (for the backend)
- Node.js (LTS recommended) and pnpm (for the frontend)
- Git

### Backend Setup

1. Navigate to the `backend` directory:
   ```bash
   cd educational-pdf-generator-app/backend
   ```
2. Create and activate a Python virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
3. Install the required Python packages:
   ```bash
   pip install -r requirements.txt
   ```
4. Set up environment variables (e.g., database connection strings, API keys) as needed. A `.env` file might be required based on the application's configuration.

5. Run the backend application:
   ```bash
   python src/main.py # Or equivalent command to start your Flask/FastAPI app
   ```

### Frontend Setup

1. Navigate to the `frontend` directory:
   ```bash
   cd educational-pdf-generator-app/frontend
   ```
2. Install frontend dependencies using pnpm:
   ```bash
   pnpm install
   ```
3. Set up environment variables if necessary (e.g., API endpoint URL). A `.env` file might be required.

4. Run the frontend development server:
   ```bash
   pnpm dev
   ```

## Usage

Once both the backend and frontend are running:

1. Access the frontend application in your web browser (usually `http://localhost:5173` or similar).
2. Use the interface to input the necessary information for PDF generation.
3. The frontend will communicate with the backend API to generate and retrieve the PDF.

## Contributing

Contributions are welcome! Please follow standard GitHub flow:

1. Fork the repository.
2. Create a new branch (`git checkout -b feature/your-feature-name`).
3. Make your changes.
4. Commit your changes (`git commit -m 'Add new feature'`).
5. Push to the branch (`git push origin feature/your-feature-name`).
6. Open a Pull Request.

## License

This project is licensed under the MIT License - see the `LICENSE` file for details (if available).

