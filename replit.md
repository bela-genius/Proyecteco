# EcoCamilo 🌍

## Overview
EcoCamilo is a bilingual (Spanish/English) educational environmental website for Institución Educativa Camilo Torres. The site showcases the school's PRAE (Proyecto Ambiental Escolar) environmental project with the slogan "¡La Camilo Torres se pinta de verde!" (Camilo Torres goes green!).

## Project Purpose
- Promote environmental awareness through the PRAE initiative
- Share recycling campaign results and environmental achievements
- Provide ecological tips and recommendations in both Spanish and English
- Highlight solidarity campaigns like the Used Clothing Bazaar and Bottles of Love
- Showcase strategic partnerships with CORPOURABÁ
- Foster community engagement in environmental activities

## Technology Stack
- **Backend**: Flask (Python 3.11) with Flask-CORS
- **Frontend**: Bootstrap 5
- **Templating**: Jinja2
- **Icons**: Font Awesome 6
- **Animations**: AOS (Animate On Scroll) library
- **Features**: Dark/Light mode toggle with localStorage persistence
- **Styling**: Custom CSS with green/beige/brown eco-friendly palette

## Project Structure
```
.
├── app.py                      # Main Flask application with recycling data
├── templates/
│   ├── base.html              # Base template with bilingual navigation & dark mode
│   ├── index.html             # Homepage with bilingual carousel
│   ├── jornadas.html          # Recycling campaigns with data table
│   ├── consejos.html          # 10 ecological tips (bilingual)
│   ├── bazar.html             # Bazaar & Bottles of Love campaigns
│   ├── alianzas.html          # CORPOURABÁ partnership
│   └── contacto.html          # Bilingual contact form
├── static/
│   ├── css/
│   │   └── style.css          # Custom styles with dark mode support
│   ├── js/
│   │   └── main.js            # Dark mode toggle & AOS initialization
│   └── images/                # Image assets
├── requirements.txt           # Python dependencies
└── Procfile                   # Deployment configuration
```

## Features
1. **Bilingual Content**: All content available in Spanish and English
2. **Dark/Light Mode**: Toggle button with localStorage persistence
3. **Animated Carousel**: Bilingual environmental messages on homepage
4. **Recycling Data**: Table showing 4 recycling campaigns (Oct 2024 - May 2025) with weight and value data
5. **10 Ecological Tips**: Fully bilingual tips cards with hover animations
6. **Solidarity Campaigns**: Used Clothing Bazaar (June 2025) and Bottles of Love
7. **Partnership Section**: Information about alliance with CORPOURABÁ
8. **Contact Form**: Bilingual form with success message
9. **Responsive Design**: Mobile-friendly layout using Bootstrap 5
10. **AOS Animations**: Smooth scroll animations throughout

## Routes
- `/` - Homepage with bilingual slider
- `/jornadas` - Recycling campaigns (Jornadas PRAE)
- `/consejos` - Ecological tips (10 bilingual recommendations)
- `/bazar` - Bazaar & Campaigns (clothing bazaar, bottles of love)
- `/alianzas` - Strategic partnerships (CORPOURABÁ alliance)
- `/contacto` - Contact form (bilingual, GET and POST)

## Recycling Campaign Data
- October 2024: 75.1 kg - $97,100
- February 2025: 86 kg - $97,200
- March 2025: 71 kg - $92,700
- May 2025: 85 kg - $97,000
- **Total**: 317.1 kg - $384,000

## Recent Changes
- 2024-11-04: Complete rebuild as EcoCamilo with bilingual content
- Implemented dark/light mode toggle with CSS variables
- Added recycling data table from bulletin
- Created all 6 sections with bilingual content
- Integrated AOS animations for smooth scrolling effects
- Added Flask-CORS for API support
- Implemented green/beige/brown eco-friendly color palette
- Added gunicorn for production deployment

## Configuration
- Server runs on `0.0.0.0:5000` for Replit compatibility
- Session secret key from environment variable `SESSION_SECRET`
- Debug mode enabled for development
- CORS enabled for cross-origin requests

## Design Theme
**Light Mode:**
- Primary: Green tones (#2d7a3e, #4a9960)
- Secondary: Beige backgrounds (#f5f1e8)
- Accent: Light green (#8bc34a)

**Dark Mode:**
- Primary: Lighter greens (#4a9960, #66bb6a)
- Backgrounds: Dark browns and blacks (#1a1a1a, #2c2823)
- Maintains accessibility and readability

## Bulletin Content Source
Based on "Eco Camilo – ¡La Camilo Torres se pinta de verde!" bulletin from July 2025, including:
- PRAE project description and objectives
- 4 recycling campaign results with specific data
- Planting and beautification campaigns
- 10 ecological tips for students
- Used Clothing Bazaar (June 2025)
- Bottles of Love campaign details
- CORPOURABÁ partnership activities
