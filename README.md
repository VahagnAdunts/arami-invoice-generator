# ARAMI Invoice Generator

A Python-based web application for generating professional invoices for ARAMI Vacation Homes Rental CO LLC.

## Features

- Clean, professional web form for invoice data input
- PDF invoice generation matching the company template
- Automatic invoice number generation (check-in date - 1)
- Tax calculation (5% VAT)
- Balance due calculation
- Company branding with logo

## Setup Instructions

1. **Activate the virtual environment:**
   ```bash
   source venv/bin/activate
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   python app.py
   ```

4. **Access the application:**
   Open your browser and go to `http://localhost:5000`

## Usage

1. Fill out the web form with:
   - Check-in and check-out dates
   - Apartment name and bedroom count
   - Total amount and amount paid
   - Contact person details and ID number

2. Click "Generate Invoice" to download the PDF

3. The invoice will be generated with:
   - Automatic invoice number (format: DDMMYY-1)
   - Company information from ARAMI
   - Professional formatting matching the template
   - Tax calculations and balance due

## Project Structure

```
invoice_generator/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── templates/
│   └── index.html        # Web form template
├── static/
│   ├── logo.svg         # Company logo
│   └── [generated PDFs] # Generated invoice files
└── venv/                # Virtual environment
```

## Company Information

The application uses the following company details from the invoice template:
- **Company:** Arami Vacation Homes Rental CO LLC
- **TRN:** 104292981800001
- **VAT:** 104292981800003
- **License:** 1345288
- **Address:** Al Diyar, Al Wasl, Dubai, UAE

## Technical Details

- **Framework:** Flask (Python web framework)
- **PDF Generation:** ReportLab
- **Styling:** Custom CSS for professional form design
- **Logo:** SVG format for scalability

## Notes

- Invoice numbers are generated as "check-in date - 1" (e.g., 161125-1)
- Tax rate is set to 5% (UAE VAT)
- All amounts are in AED (UAE Dirham)
- Generated PDFs are saved in the static directory

