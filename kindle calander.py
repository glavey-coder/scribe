import argparse
import calendar
import os
from datetime import datetime

from reportlab.lib.pagesizes import A5, landscape
from reportlab.lib.units import inch
from reportlab.pdfgen import canvas


def draw_calendar_page(pdf, year: int, month: int, cal: calendar.Calendar) -> None:
    """Render a single month page onto the provided canvas."""
    width, height = landscape(A5)
    margin = 0.4 * inch
    notes_height = 1.0 * inch

    # Typography
    pdf.setFont("Helvetica-Bold", 14)
    pdf.drawCentredString(width / 2, height - margin * 0.7, f"{calendar.month_name[month]} {year}")

    pdf.setFont("Helvetica", 10)
    days = list(cal.iterweekdays())
    day_labels = [calendar.day_abbr[d] for d in days]

    header_y = height - margin - 0.5 * inch
    grid_top = header_y - 0.2 * inch
    grid_bottom = margin + notes_height + 0.2 * inch
    grid_height = grid_top - grid_bottom
    grid_width = width - 2 * margin

    cell_width = grid_width / 7
    cell_height = grid_height / 6  # six rows to cover all month layouts

    # Day labels
    for i, label in enumerate(day_labels):
        center_x = margin + i * cell_width + cell_width / 2
        pdf.drawCentredString(center_x, header_y, label)

    # Grid lines
    pdf.setLineWidth(0.5)
    for col in range(8):
        x = margin + col * cell_width
        pdf.line(x, grid_top, x, grid_bottom)
    for row in range(7):
        y = grid_top - row * cell_height
        pdf.line(margin, y, margin + grid_width, y)

    # Dates
    pdf.setFont("Helvetica", 9)
    for row_idx, week in enumerate(cal.monthdayscalendar(year, month)):
        for col_idx, day in enumerate(week):
            if day == 0:
                continue
            x = margin + col_idx * cell_width + 4
            y = grid_top - row_idx * cell_height - 12
            pdf.drawString(x, y, str(day))

    # Notes area
    pdf.setFont("Helvetica", 10)
    pdf.drawString(margin, margin + notes_height + 6, "Notes")
    pdf.rect(margin, margin, grid_width, notes_height)


def month_from_string(value: str) -> int:
    """Parse month from int or name; raises ValueError on invalid input."""
    try:
        month_int = int(value)
        if 1 <= month_int <= 12:
            return month_int
    except ValueError:
        pass

    value_lower = value.strip().lower()
    for idx in range(1, 13):
        if value_lower in {calendar.month_name[idx].lower(), calendar.month_abbr[idx].lower()}:
            return idx
    raise ValueError(f"Invalid month: {value}")


def ensure_output_dir(path: str) -> None:
    if not os.path.exists(path):
        os.makedirs(path, exist_ok=True)


def generate_calendar(year: int, month: int | None, all_months: bool, start_monday: bool, output_dir: str) -> list[str]:
    """Generate one or all month calendars; returns list of written file paths."""
    ensure_output_dir(output_dir)
    first_weekday = calendar.MONDAY if start_monday else calendar.SUNDAY
    cal = calendar.Calendar(firstweekday=first_weekday)

    written_files: list[str] = []
    if all_months:
        file_name = os.path.join(output_dir, f"calendar-{year}.pdf")
        pdf = canvas.Canvas(file_name, pagesize=landscape(A5))
        for m in range(1, 13):
            draw_calendar_page(pdf, year, m, cal)
            if m < 12:
                pdf.showPage()
        pdf.save()
        written_files.append(file_name)
    else:
        if month is None:
            raise ValueError("Month must be provided when not generating all months.")
        file_name = os.path.join(output_dir, f"calendar-{year}-{month:02}.pdf")
        pdf = canvas.Canvas(file_name, pagesize=landscape(A5))
        draw_calendar_page(pdf, year, month, cal)
        pdf.save()
        written_files.append(file_name)

    return written_files


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Generate Kindle-friendly A5 calendar PDFs.")
    parser.add_argument("--year", type=int, default=2025, help="Year for the calendar (default: 2025).")
    parser.add_argument(
        "--month",
        type=str,
        help="Month to generate (number or name). If omitted, defaults to all months.",
    )
    parser.add_argument(
        "--all-months",
        action="store_true",
        help="Generate all months into a single PDF (default when no month is provided).",
    )
    parser.add_argument(
        "--start-monday",
        action="store_true",
        help="Start the week on Monday instead of Sunday.",
    )
    parser.add_argument(
        "--output-dir",
        default="output",
        help="Directory to place generated PDFs (default: output).",
    )
    return parser


def main() -> None:
    parser = build_arg_parser()
    args = parser.parse_args()

    # If neither is explicitly chosen, default to generating all months for the given year.
    if not args.all_months and args.month is None:
        args.all_months = True

    month_value: int | None = None
    if args.month is not None:
        month_value = month_from_string(args.month)

    files = generate_calendar(
        year=args.year,
        month=month_value,
        all_months=args.all_months,
        start_monday=args.start_monday,
        output_dir=args.output_dir,
    )

    for file in files:
        print(f"Wrote {file}")


if __name__ == "__main__":
    main()
