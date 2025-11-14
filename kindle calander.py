from reportlab.lib.pagesizes import landscape, A5
from reportlab.lib.units import inch
from reportlab.pdfgen import canvas
import calendar

def draw_calendar(pdf, year, month):
    # Define the dimensions
    width, height = landscape(A5)
    margin = 0.5 * inch
    box_size = (width - 2 * margin) / 7

    # Set up the canvas
    pdf.setFont("Helvetica", 12)

    # Draw the month and year
    pdf.drawString(width / 2 - inch, height - margin, f"{calendar.month_name[month]} {year}")

    # Draw the days of the week
    days = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
    for i, day in enumerate(days):
        pdf.drawString(margin + i * box_size + 10, height - 2 * margin, day)

    # Draw the dates
    cal = calendar.monthcalendar(year, month)
    for row, week in enumerate(cal):
        for col, day in enumerate(week):
            if day != 0:
                pdf.drawString(margin + col * box_size + 10, height - (3 + row) * margin, str(day))

    # Draw lines for the calendar boxes
    for i in range(8):
        pdf.line(margin + i * box_size, height - 2 * margin, margin + i * box_size, height - 7 * margin)
    for i in range(6):
        pdf.line(margin, height - (2 + i) * margin, width - margin, height - (2 + i) * margin)

    # Draw the notes section
    pdf.drawString(margin, margin + 20, "Notes:")
    pdf.rect(margin, margin, width - 2 * margin, inch)

def create_pdf_calendar(file_name, year, month):
    pdf = canvas.Canvas(file_name, pagesize=landscape(A5))
    draw_calendar(pdf, year, month)
    pdf.save()

# Example usage
create_pdf_calendar("KindleScribe_Calendar_May.pdf", 2025, 5)
