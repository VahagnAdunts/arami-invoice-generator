#!/usr/bin/env python3
"""
Test script for invoice generation
"""

import os
from datetime import datetime
from app import create_invoice_pdf

def test_invoice_generation():
    """Test the invoice generation with sample data"""
    
    # Sample data with VAT calculations
    test_data = {
        'invoice_number': '161125-1',
        'invoice_date': 'Nov 16, 2025',
        'check_in_date': '2025-11-16',
        'check_out_date': '2025-12-19',
        'apartment_name': 'Damac Vera Residences',
        'bdr_amount': '1 BDR',
        'booking_type': 'Direct',
        'payment_type': 'Nomod',
        'nights': 33,
        'price_per_night': 533.91,  # Price before VAT (477.5 AED per night)
        'subtotal': 17619.05,        # Subtotal before VAT
        'tax_amount': 880.95,        # VAT amount (5%)
        'total_amount': 18500.00,    # Total with VAT
        'amount_paid': 18500.00,
        'balance_due': 0.00,
        'bill_to_type': 'legal',
        'company_name': 'FORM 4 LLC',
        'trade_license': '2008881.01',
        'trn': '',
        'contact_person': 'Felix Allon Volker Beck',
        'customer_name': '',
        'id_number': '',
        'phone': '+971 50 123 4567',
        'email': 'contact@form4.com'
    }
    
    # Create test PDF
    test_file = 'static/test_invoice.pdf'
    create_invoice_pdf(test_file, test_data)
    
    if os.path.exists(test_file):
        print(f"✅ Test invoice generated successfully: {test_file}")
        print(f"File size: {os.path.getsize(test_file)} bytes")
    else:
        print("❌ Test invoice generation failed")

if __name__ == '__main__':
    # Ensure static directory exists
    os.makedirs('static', exist_ok=True)
    test_invoice_generation()

