from flask import Flask, render_template, request, send_file
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_RIGHT, TA_CENTER
from datetime import datetime
import os

app = Flask(__name__)

# Company information extracted from the invoice template
COMPANY_INFO = {
    'name': 'Arami Vacation Homes Rental CO LLC',
    'trn': '104292981800001',
    'vat': '104292981800003',
    'license': '1345288',
    'address': 'Al Diyar, Al Wasl, Dubai, UAE'
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate_invoice', methods=['POST'])
def generate_invoice():
    # Extract form data
    check_in_date = request.form['check_in_date']
    check_out_date = request.form['check_out_date']
    apartment_name = request.form['apartment_name']
    bdr_amount = request.form['bdr_amount']
    booking_type = request.form['booking_type']
    payment_type = request.form['payment_type']
    total_amount = float(request.form['total_amount'])
    amount_paid = float(request.form['amount_paid'])
    bill_to_type = request.form['bill_to_type']
    
    # Extract bill-to information based on type
    if bill_to_type == 'legal':
        company_name = request.form.get('company_name', '')
        trade_license = request.form.get('trade_license', '')
        trn = request.form.get('trn', '')
        contact_person = request.form.get('contact_person', '')
        phone = request.form.get('phone', '')
        email = request.form.get('email', '')
        customer_name = ''
        id_number = ''
    else:  # individual
        company_name = ''
        trade_license = ''
        trn = ''
        contact_person = ''
        customer_name = request.form.get('customer_name', '')
        id_number = request.form.get('id_number', '')
        phone = request.form.get('phone', '')
        email = request.form.get('email', '')
    
    # Calculate balance due
    balance_due = total_amount - amount_paid
    
    # Generate invoice number (check-in date - 1)
    invoice_date = datetime.strptime(check_in_date, '%Y-%m-%d')
    invoice_number = f"{invoice_date.strftime('%d%m%y')}-1"
    
    # Calculate nights
    check_in = datetime.strptime(check_in_date, '%Y-%m-%d')
    check_out = datetime.strptime(check_out_date, '%Y-%m-%d')
    nights = (check_out - check_in).days
    
    # Calculate VAT components
    # total_amount is now treated as amount WITH VAT
    tax_rate = 0.05
    subtotal = total_amount / (1 + tax_rate)  # Amount before VAT
    tax_amount = total_amount - subtotal      # VAT amount
    
    # Calculate price per night (before VAT)
    price_per_night = subtotal / nights
    
    # Create PDF
    filename = f"invoice_{invoice_number}.pdf"
    filepath = os.path.join('static', filename)
    
    create_invoice_pdf(filepath, {
        'invoice_number': invoice_number,
        'invoice_date': invoice_date.strftime('%b %d, %Y'),
        'check_in_date': check_in_date,
        'check_out_date': check_out_date,
        'apartment_name': apartment_name,
        'bdr_amount': bdr_amount,
        'booking_type': booking_type,
        'payment_type': payment_type,
        'nights': nights,
        'price_per_night': price_per_night,  # Price before VAT
        'subtotal': subtotal,                # Subtotal before VAT
        'tax_amount': tax_amount,            # VAT amount
        'total_amount': total_amount,        # Total with VAT
        'amount_paid': amount_paid,
        'balance_due': balance_due,
        'bill_to_type': bill_to_type,
        'company_name': company_name,
        'trade_license': trade_license,
        'trn': trn,
        'contact_person': contact_person,
        'customer_name': customer_name,
        'id_number': id_number,
        'phone': phone,
        'email': email
    })
    
    return send_file(filepath, as_attachment=True, download_name=filename)

def create_invoice_pdf(filepath, data):
    # Optimize for single page with minimal margins
    doc = SimpleDocTemplate(filepath, pagesize=letter, 
                           rightMargin=40, leftMargin=40, 
                           topMargin=40, bottomMargin=40)
    story = []
    styles = getSampleStyleSheet()
    
    # Professional custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=28,
        textColor=colors.HexColor('#1a1a1a'),
        alignment=TA_LEFT,
        spaceAfter=25,
        fontName='Helvetica-Bold',
        leading=32
    )
    
    invoice_title_style = ParagraphStyle(
        'InvoiceTitle',
        parent=styles['Heading2'],
        fontSize=18,
        textColor=colors.HexColor('#2c3e50'),
        alignment=TA_RIGHT,
        spaceAfter=15,
        fontName='Helvetica-Bold',
        leading=22
    )
    
    header_style = ParagraphStyle(
        'Header',
        parent=styles['Normal'],
        fontSize=11,
        textColor=colors.HexColor('#34495e'),
        alignment=TA_LEFT,
        fontName='Helvetica',
        leading=14,
        spaceAfter=8
    )
    
    right_style = ParagraphStyle(
        'Right',
        parent=styles['Normal'],
        fontSize=11,
        textColor=colors.HexColor('#34495e'),
        alignment=TA_RIGHT,
        fontName='Helvetica',
        leading=14,
        spaceAfter=8
    )
    
    company_style = ParagraphStyle(
        'Company',
        parent=styles['Normal'],
        fontSize=12,
        textColor=colors.HexColor('#2c3e50'),
        alignment=TA_LEFT,
        fontName='Helvetica-Bold',
        leading=16,
        spaceAfter=12
    )
    
    bill_to_style = ParagraphStyle(
        'BillTo',
        parent=styles['Normal'],
        fontSize=11,
        textColor=colors.HexColor('#34495e'),
        alignment=TA_LEFT,
        fontName='Helvetica',
        leading=14,
        spaceAfter=8
    )
    
    balance_style = ParagraphStyle(
        'Balance',
        parent=styles['Normal'],
        fontSize=14,
        textColor=colors.HexColor('#e74c3c'),
        alignment=TA_RIGHT,
        fontName='Helvetica-Bold',
        leading=18,
        spaceAfter=15
    )
    
    # Professional header with company branding and logo
    try:
        # Try to add the new logo image with correct size
        logo_path = os.path.join('static', 'logo_new.png')
        if os.path.exists(logo_path):
            # Add the new logo image with adjusted proportions
            logo = Image(logo_path, width=1.1*inch, height=0.8*inch)
            logo.hAlign = 'LEFT'
            story.append(logo)
            story.append(Spacer(1, 10))
        else:
            # Fallback to text if logo not found
            story.append(Paragraph("ARAMI", title_style))
    except Exception as e:
        # Fallback to text if there's any error with the logo
        print(f"Logo loading error: {e}")
        story.append(Paragraph("ARAMI", title_style))
    
    # Professional invoice header with enhanced styling
    invoice_header = f"""
    <para align=right>
    <b>INVOICE</b><br/>
    <font name="Helvetica-Bold" size="14" color="#2c3e50">#{data['invoice_number']}</font>
    </para>
    """
    story.append(Paragraph(invoice_header, invoice_title_style))
    
    # Professional invoice details with dynamic booking and payment types
    invoice_details = f"""
    <para align=right>
    <b>Date:</b> {data['invoice_date']}<br/>
    <b>Booking Type:</b> {data['booking_type']}<br/>
    <b>Due Date:</b> {data['invoice_date']}<br/>
    <b>Payment Type:</b> {data['payment_type']}
    </para>
    """
    story.append(Paragraph(invoice_details, right_style))
    
    # Enhanced balance due with professional styling
    balance_due = f"""
    <para align=right>
    <b>Balance Due:</b> <font color="#e74c3c">AED {data['balance_due']:.2f}</font>
    </para>
    """
    story.append(Paragraph(balance_due, balance_style))
    
    story.append(Spacer(1, 15))
    
    # Professional company information with enhanced styling
    company_info = f"""
    <para>
    <b><font name="Helvetica-Bold" size="13" color="#2c3e50">{COMPANY_INFO['name']}</font></b><br/>
    <font name="Helvetica" size="10" color="#7f8c8d">TRN:</font> <font name="Helvetica-Bold">{COMPANY_INFO['trn']}</font><br/>
    <font name="Helvetica" size="10" color="#7f8c8d">VAT:</font> <font name="Helvetica-Bold">{COMPANY_INFO['vat']}</font><br/>
    <font name="Helvetica" size="10" color="#7f8c8d">Trade License Number:</font> <font name="Helvetica-Bold">{COMPANY_INFO['license']}</font><br/>
    <font name="Helvetica" size="10" color="#7f8c8d">{COMPANY_INFO['address']}</font>
    </para>
    """
    story.append(Paragraph(company_info, company_style))
    
    story.append(Spacer(1, 12))
    
    # Dynamic bill to information based on type
    if data['bill_to_type'] == 'legal':
        bill_to = f"""
        <para>
        <b><font name="Helvetica-Bold" size="12" color="#2c3e50">Bill To:</font></b><br/>
        <font name="Helvetica-Bold" size="11" color="#34495e">{data['company_name']}</font><br/>
        """
        if data['trade_license']:
            bill_to += f'<font name="Helvetica" size="10" color="#7f8c8d">License Number:</font> <font name="Helvetica-Bold">{data["trade_license"]}</font><br/>'
        if data['trn']:
            bill_to += f'<font name="Helvetica" size="10" color="#7f8c8d">TRN:</font> <font name="Helvetica-Bold">{data["trn"]}</font><br/>'
        if data['contact_person']:
            bill_to += f'<br/><font name="Helvetica-Bold" size="11" color="#2c3e50">Contact Person</font><br/><font name="Helvetica" size="11" color="#34495e">{data["contact_person"]}</font><br/>'
        if data['phone']:
            bill_to += f'<font name="Helvetica" size="10" color="#7f8c8d">Phone:</font> <font name="Helvetica-Bold">{data["phone"]}</font><br/>'
        if data['email']:
            bill_to += f'<font name="Helvetica" size="10" color="#7f8c8d">Email:</font> <font name="Helvetica-Bold">{data["email"]}</font>'
        bill_to += '</para>'
    else:  # individual
        bill_to = f"""
        <para>
        <b><font name="Helvetica-Bold" size="12" color="#2c3e50">Bill To:</font></b><br/>
        <font name="Helvetica-Bold" size="11" color="#34495e">{data['customer_name']}</font><br/>
        <font name="Helvetica" size="10" color="#7f8c8d">ID/Passport:</font> <font name="Helvetica-Bold">{data['id_number']}</font><br/>
        """
        if data['phone']:
            bill_to += f'<font name="Helvetica" size="10" color="#7f8c8d">Phone:</font> <font name="Helvetica-Bold">{data["phone"]}</font><br/>'
        if data['email']:
            bill_to += f'<font name="Helvetica" size="10" color="#7f8c8d">Email:</font> <font name="Helvetica-Bold">{data["email"]}</font>'
        bill_to += '</para>'
    
    story.append(Paragraph(bill_to, bill_to_style))
    
    story.append(Spacer(1, 12))
    
    # Professional line items table with price before VAT and wrapped text
    # Break the long description into multiple lines for better readability
    item_description = f"Accommodation Services for {data['check_in_date']} - {data['check_out_date']}\n{data['apartment_name']} {data['bdr_amount']}"
    
    table_data = [
        ['Item', 'Nights', 'Price', 'Amount'],
        [item_description, 
         str(data['nights']), 
         f"AED {data['price_per_night']:.2f}",  # Price before VAT
         f"AED {data['subtotal']:.2f}"]         # Subtotal before VAT
    ]
    
    # Create table with proper text wrapping and multi-line support
    table = Table(table_data, colWidths=[4.0*inch, 0.8*inch, 1.2*inch, 1.2*inch], repeatRows=1)
    table.setStyle(TableStyle([
        # Header row styling
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#34495e')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('ALIGN', (0, 0), (0, 0), 'LEFT'),
        ('ALIGN', (1, 0), (1, 0), 'CENTER'),
        ('ALIGN', (2, 0), (2, 0), 'CENTER'),
        ('ALIGN', (3, 0), (3, 0), 'RIGHT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 10),
        ('TOPPADDING', (0, 0), (-1, 0), 10),
        ('LEFTPADDING', (0, 0), (-1, 0), 6),
        ('RIGHTPADDING', (0, 0), (-1, 0), 6),
        
        # Data row styling with enhanced text wrapping
        ('BACKGROUND', (0, 1), (-1, 1), colors.HexColor('#f8f9fa')),
        ('TEXTCOLOR', (0, 1), (-1, 1), colors.HexColor('#2c3e50')),
        ('ALIGN', (0, 1), (0, 1), 'LEFT'),
        ('ALIGN', (1, 1), (1, 1), 'CENTER'),
        ('ALIGN', (2, 1), (2, 1), 'CENTER'),
        ('ALIGN', (3, 1), (3, 1), 'RIGHT'),
        ('FONTNAME', (0, 1), (-1, 1), 'Helvetica'),
        ('FONTSIZE', (0, 1), (-1, 1), 9),
        ('BOTTOMPADDING', (0, 1), (-1, 1), 12),  # Increased for multi-line text
        ('TOPPADDING', (0, 1), (-1, 1), 12),    # Increased for multi-line text
        ('LEFTPADDING', (0, 1), (-1, 1), 6),
        ('RIGHTPADDING', (0, 1), (-1, 1), 6),
        ('VALIGN', (0, 1), (0, 1), 'TOP'),      # Enable text wrapping
        ('WORDWRAP', (0, 1), (0, 1), 'CJK'),    # Enable word wrapping for long text
        
        # Grid lines
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#bdc3c7')),
        ('LINEBELOW', (0, 0), (-1, 0), 2, colors.HexColor('#34495e')),
    ]))
    
    story.append(table)
    story.append(Spacer(1, 10))
    
    # Professional summary section with VAT breakdown
    summary_data = [
        ['', '', 'Subtotal:', f"AED {data['subtotal']:.2f}"],
        ['', '', 'Tax (5%):', f"AED {data['tax_amount']:.2f}"],
        ['', '', 'Total:', f"AED {data['total_amount']:.2f}"],
        ['', '', 'Amount Paid:', f"AED {data['amount_paid']:.2f}"]
    ]
    
    summary_table = Table(summary_data, colWidths=[2*inch, 2*inch, 2*inch, 2*inch])
    summary_table.setStyle(TableStyle([
        ('ALIGN', (2, 0), (3, -1), 'RIGHT'),
        ('FONTNAME', (2, 0), (3, -1), 'Helvetica'),
        ('FONTSIZE', (2, 0), (3, -1), 10),
        ('TEXTCOLOR', (2, 0), (3, -1), colors.HexColor('#2c3e50')),
        ('BOTTOMPADDING', (2, 0), (3, -1), 6),
        ('TOPPADDING', (2, 0), (3, -1), 6),
        ('FONTNAME', (2, 2), (3, 2), 'Helvetica-Bold'),  # Total row
        ('FONTSIZE', (2, 2), (3, 2), 11),
        ('TEXTCOLOR', (2, 2), (3, 2), colors.HexColor('#2c3e50')),
        ('LINEABOVE', (2, 2), (3, 2), 1, colors.HexColor('#bdc3c7')),
        ('FONTNAME', (2, 3), (3, 3), 'Helvetica-Bold'),  # Amount Paid row
        ('TEXTCOLOR', (2, 3), (3, 3), colors.HexColor('#27ae60')),
    ]))
    
    story.append(summary_table)
    
    # Compact additional details section for single page
    story.append(Spacer(1, 10))
    
    additional_details = f"""
    <para>
    <b><font name="Helvetica-Bold" size="9" color="#2c3e50">Property Details:</font></b>
    <font name="Helvetica" size="8" color="#34495e">Building: {data['apartment_name']}</font><br/>
    <font name="Helvetica" size="8" color="#7f8c8d">Check-in: 15:00 | Check-out: 12:00 | Instructions sent 1 day before arrival</font>
    </para>
    """
    story.append(Paragraph(additional_details, header_style))
    
    doc.build(story)

if __name__ == '__main__':
    # Create static directory if it doesn't exist
    os.makedirs('static', exist_ok=True)
    
    # Get port from environment variable (for Render deployment)
    port = int(os.environ.get('PORT', 5000))
    
    # Run the app
    app.run(host='0.0.0.0', port=port, debug=False)
