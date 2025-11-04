# EcoMitted 🌍

## Overview
EcoMitted is an educational environmental awareness website for Institución Educativa Camilo Torres. The site showcases the school's commitment to environmental protection through various sections including eco-friendly recommendations, motivational content, and information about the PRAE (Proyecto Ambiental Escolar).

## Project Purpose
- Promote environmental consciousness among students, teachers, and families
- Share ecological recommendations and best practices
- Document the school's environmental projects and achievements
- Inspire action through motivational quotes and messages
- Provide a contact point for community engagement

## Technology Stack
- **Backend**: Flask (Python 3.11)
- **Frontend**: Bootstrap 5
- **Templating**: Jinja2
- **Icons**: Font Awesome 6
- **Styling**: Custom CSS with green environmental theme

## Project Structure
```
.
├── app.py                  # Main Flask application
├── templates/              # HTML templates
│   ├── base.html          # Base template with navigation and footer
│   ├── index.html         # Homepage with carousel
│   ├── recomendaciones.html  # Eco-friendly tips
│   ├── motivacion.html    # Inspirational quotes
│   ├── prae.html          # PRAE project information
│   └── contacto.html      # Contact form
├── static/
│   ├── css/
│   │   └── style.css      # Custom styles
│   └── images/            # Image assets
├── requirements.txt       # Python dependencies
└── Procfile              # Deployment configuration
```

## Features
1. **Homepage**: Interactive carousel with environmental messages
2. **Recomendaciones**: Cards with eco-friendly tips (reduce plastic, plant trees, save water, etc.)
3. **Motivación**: Inspirational environmental quotes
4. **PRAE**: Information about the school's environmental project with timeline and impact statistics
5. **Contacto**: Contact form for inquiries and participation
6. **Responsive Design**: Mobile-friendly layout using Bootstrap
7. **Green Theme**: Environmentally-themed colors and icons

## Routes
- `/` - Homepage
- `/recomendaciones` - Eco-friendly recommendations
- `/motivacion` - Motivational content
- `/prae` - PRAE project information
- `/contacto` - Contact form (GET and POST)

## Recent Changes
- 2024-11-04: Initial project creation with all main features
- Complete Flask application with all routes
- All HTML templates with Bootstrap styling
- Custom CSS with green environmental theme
- Contact form with success message feedback

## Configuration
- Server runs on `0.0.0.0:5000` for Replit compatibility
- Session secret key from environment variable `SESSION_SECRET`
- Debug mode enabled for development

## Design Theme
- Primary color: Green (#2ecc71)
- Gradient backgrounds for headers and sections
- Card-based layouts with hover effects
- Environmental icons throughout
- Clean, modern, and accessible design
