# MHFADev - Website Development Service Platform

## Overview

MHFADev is a professional website development service platform built with Streamlit. The application features a complete order management system with integrated payment gateway (GoPay/DANA), dynamic form customization, Discord notifications, and responsive mobile-first design. It provides a professional commercial experience for clients to order website development services.

## Recent Changes (November 7, 2025)

### Payment System Implementation
- **GoPay Deep Linking**: Mobile users can click "Bayar" button to directly open GoPay app
- **DANA Deep Linking**: Mobile users can click "Bayar" button to directly open DANA app
- **Device Detection**: JavaScript-based detection to show deep link buttons on mobile, QR codes on desktop
- **Progressive Disclosure**: Payment details shown only when payment method selected
- **Professional UI**: Styled payment buttons with icons and responsive design

### Dynamic Form System
- **Purpose-Based Customization**: Form options (colors, designs, layouts, animations, features) automatically adjust based on selected website purpose
- **E-Commerce Focus**: Shows payment gateway, shopping cart, product catalog options
- **Landing Page Focus**: Shows conversion optimization, CTA, newsletter features
- **Blog Focus**: Shows content management, commenting, SEO options
- **Implemented in**: `form_options.py` with mappings for each website type

### Responsive Design Improvements
- **Mobile-First Approach**: CSS media queries for all screen sizes
- **Touch-Friendly**: Larger tap targets on mobile devices
- **Flexible Layouts**: Responsive grids and columns
- **Typography Scaling**: Proper font sizing for all devices

### Deployment Configuration
- **Removed**: `vercel.json` (incompatible with Streamlit)
- **Added**: `Procfile` for Heroku/Railway/Render deployment
- **Added**: `runtime.txt` to specify Python version
- **Updated**: Comprehensive deployment guide with alternatives (Streamlit Cloud, Railway, Heroku, Render)
- **Important**: Streamlit cannot be deployed directly to Vercel due to serverless architecture limitations

### Integration Updates
- **Discord Webhook**: Environment-based configuration for order notifications
- **Database**: PostgreSQL integration with order storage
- **Environment Variables**: Proper handling for production deployment

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture

**Framework**: Streamlit (Python-based web framework)
- **Rationale**: Streamlit provides rapid prototyping and deployment capabilities for Python-based web applications without requiring separate frontend/backend codebases
- **Pros**: Quick development, Python-native, built-in reactivity
- **Cons**: Limited customization compared to traditional frontend frameworks

**UI Design Pattern**: Single-page application with wide layout
- Custom CSS injection for styling beyond Streamlit's defaults
- Gradient-based color scheme (dark purple to blue tones)
- Google Fonts integration (Poppins font family)
- CSS animations for visual effects (fade-in, glow effects)

**Page Configuration**:
- Wide layout mode for maximum content display
- Collapsed sidebar by default for cleaner presentation
- Custom page title and icon for branding

### Styling Approach

**Custom CSS Implementation**:
- Embedded CSS within Python using Streamlit's HTML rendering
- Fixed gradient background using multiple color stops
- Responsive typography with rem-based sizing
- Animation keyframes for interactive elements
- Text gradient effects using webkit properties

**Design System**:
- Primary gradient: Deep purple (#0f0c29) to medium purple (#302b63) to dark blue (#24243e)
- Accent colors: Cyan to blue gradient (#00f2fe to #4facfe)
- Typography hierarchy with varying font weights (300-700)
- Consistent spacing using padding and margins

### Application Structure

**Entry Point**: `app.py`
- Main application file with order form
- Multi-step form with client information, project details, design preferences
- Dynamic form options based on website purpose selection
- File upload functionality for reference materials
- Session state management for form progression

**Payment Module**: `pages/3_Payment_Page.py`
- Professional payment interface with multiple payment methods
- GoPay/DANA deep linking for mobile devices
- QR code fallback for desktop
- Payment confirmation and order submission
- Integration with database and Discord notifications

**Payment Service**: `payment_service.py`
- QR code generation for GoPay, DANA, and Bank Transfer
- Deep link URL generation for mobile apps
- Device detection utilities

**Form Options**: `form_options.py`
- Dynamic form option mappings based on website purpose
- Functions: `get_color_theme_options()`, `get_design_options()`, `get_layout_options()`, `get_animation_options()`, `get_feature_options()`
- Each function returns filtered, relevant options for selected website type

**Discord Service**: `discord_service.py`
- Webhook-based notification system
- Sends formatted order notifications to Discord channel
- Environment variable configuration for deployment compatibility

**Database Module**: `database.py`
- PostgreSQL database connection management
- Order storage and retrieval
- Schema: orders table with all form fields, payment info, timestamps
- Connection pooling and error handling

## External Dependencies

### Python Packages

**Streamlit** (1.31.0): Core web application framework
- UI components, page configuration, and rendering engine
- Session state management for multi-step forms
- File upload handling

**psycopg2-binary** (2.9.9): PostgreSQL database adapter
- Database connection and query execution
- Used for order storage and retrieval

**python-dotenv** (1.0.0): Environment variable management
- Loads .env file for local development
- Production uses platform-specific environment variables

**qrcode** (7.4.2): QR code generation
- Generates payment QR codes for GoPay, DANA, Bank Transfer
- Includes deep link URLs for mobile app integration

**Pillow** (10.2.0): Image processing library
- Required dependency for qrcode
- Handles QR code image generation

**requests** (2.31.0): HTTP library
- Discord webhook API calls
- Future API integrations

### External Integrations

**Discord Webhook**: Order notification system
- Real-time notifications when orders are submitted
- Formatted embed messages with order details
- Requires: `DISCORD_WEBHOOK_URL` environment variable

**Google Fonts API**: Typography enhancement
- Poppins font family with multiple weights (300, 400, 500, 600, 700)
- Loaded via CDN for consistent cross-platform rendering

### Environment Variables Required

**Discord Configuration**:
- `DISCORD_WEBHOOK_URL`: Discord webhook URL for notifications

**Payment Configuration**:
- `GOPAY_PHONE`: Phone number for GoPay account
- `GOPAY_NAME`: Name for GoPay account
- `DANA_PHONE`: Phone number for DANA account
- `DANA_NAME`: Name for DANA account
- `BANK_NAME`: Bank name for transfer
- `BANK_ACCOUNT`: Bank account number
- `BANK_ACCOUNT_NAME`: Bank account holder name

**Database Configuration**:
- `DATABASE_URL`: PostgreSQL connection string

### Development Environment

**Platform**: Replit-based development
- Nix-based workspace configuration
- Python 3.11 runtime environment
- Streamlit workflow configured on port 5000

### Deployment Platforms

**Recommended Platforms** (in order of preference):
1. **Streamlit Community Cloud**: Free, native Streamlit support, auto-deploy from GitHub
2. **Railway**: $5 credit/month, PostgreSQL included, custom domains
3. **Heroku**: Mature platform, requires Procfile configuration
4. **Render**: Free tier available, auto-deploy from GitHub

**Not Compatible**:
- **Vercel**: Serverless architecture incompatible with Streamlit's long-running server requirement

### Deployment Files

**Procfile**: Heroku/Railway/Render deployment configuration
```
web: streamlit run app.py --server.port=$PORT --server.address=0.0.0.0
```

**runtime.txt**: Python version specification
```
python-3.11.0
```

**.env.example**: Template for environment variables

**README_VERCEL.md**: Comprehensive deployment guide with step-by-step instructions for each platform