from pptx import Presentation
from pptx.util import Inches

# Create a PowerPoint presentation object
prs = Presentation()

# Slide Titles and Content
slides_content = [
    ("Top 5 Aspirational Dreams for Men Over 50", "An overview of goals and dreams for a significant and exciting chapter."),
    ("Discover New Horizons", "Embark on adventures, explore new cultures, and experience the world."),
    ("Never Stop Learning", "Pursue education, master new skills, and explore personal interests."),
    ("Achieve Financial Independence", "Secure financial freedom to enjoy life without constraints."),
    ("Build a Lasting Legacy", "Impact the world and leave a mark through mentoring, philanthropy, or innovation."),
    ("Cultivate Meaningful Connections", "Strengthen relationships and contribute to the community."),
    ("Embracing the Journey Ahead", "Pursue these goals with passion and embrace the opportunities of life after 50."),
]

# Function to add slides
def add_slide(title, content):
    slide_layout = prs.slide_layouts[1]  # 0 is the title slide, 1 is title and content
    slide = prs.slides.add_slide(slide_layout)
    title_placeholder = slide.shapes.title
    body_placeholder = slide.placeholders[1]
    
    title_placeholder.text = title
    body_placeholder.text = content

# Add slides to the presentation
for title, content in slides_content:
    add_slide(title, content)

# Save the presentation
presentation_path = "C:\\Users\\seang\\Documents\\aspioorational.pptx"
prs.save(presentation_path)

presentation_path
