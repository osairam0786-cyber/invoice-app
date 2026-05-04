# PSL Invoice Generator

A Flask application for generating professional invoices from Word document templates.

## Features

- Upload Word documents (.docx)
- Extract case information
- Generate invoices using templates
- Download filled invoices

## Prerequisites

- Python 3.8+
- pip

## Installation

1. Clone the repository
   ```bash
   git clone https://github.com/osairam0786-cyber/invoice-app.git
   cd invoice-app
   ```

2. Create a virtual environment
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

4. Create `template.docx` in the project root with the following placeholders:
   ```
   {{case_no}}
   {{case_title}}
   {{appearance_fee}}
   {{conference_fee}}
   {{total}}
   {{amount_words}}
   ```

## Running Locally

```bash
python app.py
```

Visit `http://localhost:5000` in your browser.

## Deploying to Render

1. Push your code to GitHub
2. Connect your GitHub repository to Render
3. Render will automatically detect `render.yaml` and deploy
4. Your app will be live at `https://your-app-name.onrender.com`

## Usage

1. Open the web interface
2. Upload a .docx file
3. Click "Generate Invoice"
4. The filled invoice will be downloaded

## Project Structure

```
invoice-app/
├── app.py              # Main Flask application
├── template.docx       # Invoice template (you need to create this)
├── requirements.txt    # Python dependencies
├── Procfile           # Heroku deployment config
├── render.yaml        # Render deployment config
└── README.md          # This file
```

## Technology Stack

- **Flask** - Web framework
- **python-docx** - Word document manipulation
- **docxtpl** - Template rendering for Word documents
- **gunicorn** - WSGI HTTP Server

## License

MIT