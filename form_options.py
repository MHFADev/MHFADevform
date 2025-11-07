"""
Form options yang disesuaikan dengan tujuan website
Sistem dinamis untuk memberikan pilihan yang relevan berdasarkan kebutuhan user
"""

def get_design_options(tujuan_website):
    """
    Return gaya desain yang relevan berdasarkan tujuan website
    """
    design_mapping = {
        "Company Profile / Portofolio": [
            "Professional & Corporate",
            "Modern & Minimalis",
            "Elegant & Luxury",
            "Creative & Artistic"
        ],
        "E-Commerce / Toko Online": [
            "Modern & Minimalis",
            "Colorful & Vibrant",
            "Professional & Corporate",
            "Elegant & Luxury"
        ],
        "Landing Page / Promosi": [
            "Modern & Minimalis",
            "Creative & Artistic",
            "Futuristic & Tech",
            "Colorful & Vibrant"
        ],
        "Blog / Berita": [
            "Modern & Minimalis",
            "Classic & Vintage",
            "Professional & Corporate",
            "Clean & Editorial"
        ],
        "Aplikasi Web / Dashboard": [
            "Futuristic & Tech",
            "Modern & Minimalis",
            "Professional & Corporate",
            "Dark Theme (Modern)"
        ],
        "Website Pribadi": [
            "Creative & Artistic",
            "Modern & Minimalis",
            "Playful & Fun",
            "Elegant & Luxury"
        ],
        "Edukatif / E-Learning": [
            "Modern & Minimalis",
            "Professional & Corporate",
            "Playful & Fun",
            "Clean & Editorial"
        ],
        "Komunitas / Forum": [
            "Modern & Minimalis",
            "Playful & Fun",
            "Professional & Corporate",
            "Colorful & Vibrant"
        ]
    }
    
    base_options = ["Pilih gaya desain..."]
    specific_options = design_mapping.get(tujuan_website, [
        "Modern & Minimalis",
        "Professional & Corporate",
        "Creative & Artistic",
        "Futuristic & Tech",
        "Elegant & Luxury",
        "Playful & Fun",
        "Classic & Vintage"
    ])
    
    return base_options + specific_options


def get_feature_options(tujuan_website):
    """
    Return fitur-fitur yang relevan berdasarkan tujuan website
    """
    feature_mapping = {
        "Company Profile / Portofolio": [
            "Contact Form",
            "Google Maps Integration",
            "Social Media Integration",
            "Newsletter/Email Subscription",
            "Team Member Profiles",
            "Portfolio Gallery",
            "Testimonials Section",
            "Company Timeline",
            "SEO Optimization",
            "Analytics Integration",
            "Multi Language"
        ],
        "E-Commerce / Toko Online": [
            "Product Catalog",
            "Shopping Cart",
            "Payment Gateway",
            "User Login/Register",
            "Order Tracking",
            "Product Search & Filter",
            "Wishlist",
            "Product Reviews",
            "Live Chat Support",
            "Newsletter/Email Subscription",
            "SEO Optimization",
            "Analytics Integration",
            "Multi Currency",
            "Inventory Management"
        ],
        "Landing Page / Promosi": [
            "Contact Form",
            "Newsletter/Email Subscription",
            "Call-to-Action Buttons",
            "Countdown Timer",
            "Social Proof (Testimonials)",
            "Video Integration",
            "Live Chat",
            "Lead Capture Forms",
            "Analytics Integration",
            "A/B Testing Ready",
            "Social Media Integration"
        ],
        "Blog / Berita": [
            "Blog/CMS System",
            "Content Categories",
            "Search Functionality",
            "Comment System",
            "Author Profiles",
            "Newsletter/Email Subscription",
            "Social Media Integration",
            "Related Posts",
            "SEO Optimization",
            "RSS Feed",
            "Analytics Integration"
        ],
        "Aplikasi Web / Dashboard": [
            "User Login/Register",
            "Admin Dashboard",
            "User Roles & Permissions",
            "Data Visualization",
            "Export Data (PDF, Excel)",
            "Real-time Updates",
            "Notifications System",
            "Search Functionality",
            "API Integration",
            "Database Management",
            "Analytics Integration",
            "Multi-user Support"
        ],
        "Website Pribadi": [
            "Portfolio Gallery",
            "Contact Form",
            "Social Media Integration",
            "Blog Section",
            "About Me Section",
            "Resume/CV Download",
            "Testimonials",
            "Skills Showcase",
            "Project Showcase"
        ],
        "Edukatif / E-Learning": [
            "User Login/Register",
            "Course Management",
            "Video Player Integration",
            "Quiz/Assessment System",
            "Progress Tracking",
            "Certificate Generation",
            "Discussion Forum",
            "Payment Gateway",
            "Search Functionality",
            "Student Dashboard",
            "Instructor Dashboard",
            "Analytics Integration"
        ],
        "Komunitas / Forum": [
            "User Login/Register",
            "Forum/Discussion Board",
            "User Profiles",
            "Comment System",
            "Upvote/Downvote System",
            "Private Messaging",
            "Moderation Tools",
            "Search Functionality",
            "Notifications System",
            "Social Media Integration",
            "User Reputation System"
        ]
    }
    
    return feature_mapping.get(tujuan_website, [
        "Contact Form",
        "Live Chat",
        "Google Maps Integration",
        "Social Media Integration",
        "Newsletter/Email Subscription",
        "Search Functionality",
        "User Login/Register",
        "Admin Dashboard",
        "Payment Gateway",
        "Multi Language",
        "SEO Optimization",
        "Analytics Integration",
        "Blog/CMS System",
        "Gallery/Portfolio Section"
    ])


def get_animation_options(tujuan_website):
    """
    Return jenis animasi yang relevan berdasarkan tujuan website
    """
    animation_mapping = {
        "Company Profile / Portofolio": [
            "Smooth Scrolling",
            "Fade In/Out Effects",
            "Parallax Effects",
            "Hover Effects",
            "Slide Animations",
            "Loading Animations"
        ],
        "E-Commerce / Toko Online": [
            "Smooth Scrolling",
            "Hover Effects",
            "Slide Animations",
            "Fade In/Out Effects",
            "Micro Interactions",
            "Loading Animations",
            "Product Zoom Effects"
        ],
        "Landing Page / Promosi": [
            "Parallax Effects",
            "Fade In/Out Effects",
            "Slide Animations",
            "3D Animations",
            "Hover Effects",
            "Micro Interactions",
            "Scroll Triggered Animations"
        ],
        "Blog / Berita": [
            "Smooth Scrolling",
            "Fade In/Out Effects",
            "Hover Effects",
            "Loading Animations",
            "Minimal Animations"
        ],
        "Aplikasi Web / Dashboard": [
            "Micro Interactions",
            "Loading Animations",
            "Transition Effects",
            "Hover Effects",
            "Data Animations",
            "Smooth Scrolling"
        ],
        "Website Pribadi": [
            "Creative Animations",
            "Parallax Effects",
            "3D Animations",
            "Hover Effects",
            "Slide Animations",
            "Fade In/Out Effects"
        ],
        "Edukatif / E-Learning": [
            "Smooth Scrolling",
            "Fade In/Out Effects",
            "Transition Effects",
            "Hover Effects",
            "Loading Animations",
            "Progress Animations"
        ],
        "Komunitas / Forum": [
            "Smooth Scrolling",
            "Fade In/Out Effects",
            "Hover Effects",
            "Loading Animations",
            "Micro Interactions"
        ]
    }
    
    return animation_mapping.get(tujuan_website, [
        "Smooth Scrolling",
        "Fade In/Out Effects",
        "Slide Animations",
        "Parallax Effects",
        "Hover Effects",
        "Loading Animations",
        "Transition Effects",
        "3D Animations",
        "Micro Interactions",
        "Tidak Perlu Animasi"
    ])


def get_layout_options(tujuan_website):
    """
    Return pilihan layout yang relevan berdasarkan tujuan website
    """
    layout_mapping = {
        "Company Profile / Portofolio": [
            "Single Page (One Page)",
            "Multi Page (Beberapa Halaman)",
            "Parallax Scrolling",
            "Full Screen Sections"
        ],
        "E-Commerce / Toko Online": [
            "Multi Page (Beberapa Halaman)",
            "Grid Layout",
            "Card Based",
            "Sidebar Navigation"
        ],
        "Landing Page / Promosi": [
            "Single Page (One Page)",
            "Parallax Scrolling",
            "Full Screen Sections",
            "Centered Content"
        ],
        "Blog / Berita": [
            "Multi Page (Beberapa Halaman)",
            "Grid Layout",
            "Card Based",
            "Magazine Style"
        ],
        "Aplikasi Web / Dashboard": [
            "Multi Page (Beberapa Halaman)",
            "Sidebar Navigation",
            "Grid Layout",
            "Split Screen"
        ],
        "Website Pribadi": [
            "Single Page (One Page)",
            "Parallax Scrolling",
            "Full Screen Sections",
            "Creative Layout"
        ],
        "Edukatif / E-Learning": [
            "Multi Page (Beberapa Halaman)",
            "Sidebar Navigation",
            "Grid Layout",
            "Card Based"
        ],
        "Komunitas / Forum": [
            "Multi Page (Beberapa Halaman)",
            "Sidebar Navigation",
            "Grid Layout",
            "Thread Based"
        ]
    }
    
    base_options = ["Pilih layout..."]
    specific_options = layout_mapping.get(tujuan_website, [
        "Single Page (One Page)",
        "Multi Page (Beberapa Halaman)",
        "Parallax Scrolling",
        "Grid Layout",
        "Card Based",
        "Full Screen Sections",
        "Custom Layout"
    ])
    
    return base_options + specific_options


def get_color_theme_options(tujuan_website):
    """
    Return tema warna yang relevan berdasarkan tujuan website
    """
    color_mapping = {
        "Company Profile / Portofolio": [
            "Professional Blue",
            "Corporate Gray",
            "Elegant Black & White",
            "Brand Colors",
            "Modern Gradient"
        ],
        "E-Commerce / Toko Online": [
            "Vibrant & Colorful",
            "Clean White",
            "Modern Gradient",
            "Brand Colors",
            "Trust Blue"
        ],
        "Landing Page / Promosi": [
            "Bold & Bright",
            "Modern Gradient",
            "High Contrast",
            "Brand Colors",
            "Energetic Colors"
        ],
        "Blog / Berita": [
            "Clean White",
            "Minimal Gray",
            "Classic Black & White",
            "Reading-friendly",
            "Soft Pastels"
        ],
        "Aplikasi Web / Dashboard": [
            "Dark Theme",
            "Professional Blue",
            "Modern Gradient",
            "High Contrast",
            "Tech Colors"
        ],
        "Website Pribadi": [
            "Creative & Unique",
            "Modern Gradient",
            "Pastel Colors",
            "Bold & Bright",
            "Personal Brand Colors"
        ],
        "Edukatif / E-Learning": [
            "Friendly Blue",
            "Soft Pastels",
            "Clean White",
            "Educational Green",
            "Warm Colors"
        ],
        "Komunitas / Forum": [
            "Friendly Colors",
            "Soft Pastels",
            "Modern Gradient",
            "Clean White",
            "Community Purple"
        ]
    }
    
    base_options = ["Pilih tema warna..."]
    specific_options = color_mapping.get(tujuan_website, [
        "Dark Theme (Gelap & Modern)",
        "Light Theme (Terang & Minimalis)",
        "Colorful (Penuh Warna & Energik)",
        "Gradient (Gradasi Warna)",
        "Monochrome (Hitam Putih)",
        "Custom (Sesuai Brand Colors)"
    ])
    
    return base_options + specific_options
