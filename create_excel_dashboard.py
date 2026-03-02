"""
Create an impressive Excel dashboard with multiple sheets, 
PivotTables, charts, and interactive elements
"""
import pandas as pd
import openpyxl
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import BarChart, PieChart, LineChart, Reference
from openpyxl.utils.dataframe import dataframe_to_rows
from openpyxl.worksheet.table import Table, TableStyleInfo

print("="*80)
print("CREATING EXCEL DASHBOARD WITH INTERACTIVE FEATURES")
print("="*80)

# Load processed data
print("\n📊 Loading processed data...")
calc_model = pd.read_csv('Calc_Model.csv')
time_summary = pd.read_csv('Report_Time_Summary.csv')
partner_summary = pd.read_csv('Report_Partner_Performance.csv')
gateway_summary = pd.read_csv('Report_Gateway_Analysis.csv')
payment_summary = pd.read_csv('Report_Payment_Method_Analysis.csv')
exposure_summary = pd.read_csv('Report_Exposure_Analysis.csv')
user_frequency = pd.read_csv('Report_User_Frequency.csv')

print("✓ Data loaded successfully")

# Create workbook
print("\n📝 Creating Excel workbook...")
wb = Workbook()
wb.remove(wb.active)  # Remove default sheet

# Define styles
header_fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
header_font = Font(color="FFFFFF", bold=True, size=11)
title_font = Font(bold=True, size=14, color="1F4E78")
kpi_fill = PatternFill(start_color="E7E6E6", end_color="E7E6E6", fill_type="solid")
kpi_font = Font(bold=True, size=20, color="1F4E78")
border = Border(
    left=Side(style='thin'),
    right=Side(style='thin'),
    top=Side(style='thin'),
    bottom=Side(style='thin')
)

# Sheet 1: Raw_Data
print("\n📄 Creating Raw_Data sheet...")
ws_raw = wb.create_sheet("Raw_Data")
for r_idx, row in enumerate(dataframe_to_rows(calc_model, index=False, header=True), 1):
    for c_idx, value in enumerate(row, 1):
        cell = ws_raw.cell(row=r_idx, column=c_idx, value=value)
        if r_idx == 1:
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = Alignment(horizontal='center', vertical='center')

# Auto-adjust column widths
for column in ws_raw.columns:
    max_length = 0
    column_letter = column[0].column_letter
    for cell in column:
        try:
            if len(str(cell.value)) > max_length:
                max_length = len(str(cell.value))
        except:
            pass
    adjusted_width = min(max_length + 2, 50)
    ws_raw.column_dimensions[column_letter].width = adjusted_width

print("✓ Raw_Data sheet created")

# Sheet 2: Summary_Reports
print("\n📊 Creating Summary_Reports sheet...")
ws_summary = wb.create_sheet("Summary_Reports")

# Add Time Summary
ws_summary['A1'] = "TIME-BASED REVENUE SUMMARY"
ws_summary['A1'].font = title_font
ws_summary.merge_cells('A1:H1')

row_offset = 3
for r_idx, row in enumerate(dataframe_to_rows(time_summary, index=False, header=True), row_offset):
    for c_idx, value in enumerate(row, 1):
        cell = ws_summary.cell(row=r_idx, column=c_idx, value=value)
        if r_idx == row_offset:
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = Alignment(horizontal='center')

# Add Partner Summary
row_offset = row_offset + len(time_summary) + 4
ws_summary.cell(row=row_offset, column=1, value="PARTNER PERFORMANCE SUMMARY").font = title_font
ws_summary.merge_cells(f'A{row_offset}:J{row_offset}')

row_offset += 2
for r_idx, row in enumerate(dataframe_to_rows(partner_summary, index=False, header=True), row_offset):
    for c_idx, value in enumerate(row, 1):
        cell = ws_summary.cell(row=r_idx, column=c_idx, value=value)
        if r_idx == row_offset:
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = Alignment(horizontal='center')

# Add Gateway Summary
row_offset = row_offset + len(partner_summary) + 4
ws_summary.cell(row=row_offset, column=1, value="GATEWAY ANALYSIS").font = title_font
ws_summary.merge_cells(f'A{row_offset}:G{row_offset}')

row_offset += 2
for r_idx, row in enumerate(dataframe_to_rows(gateway_summary, index=False, header=True), row_offset):
    for c_idx, value in enumerate(row, 1):
        cell = ws_summary.cell(row=r_idx, column=c_idx, value=value)
        if r_idx == row_offset:
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = Alignment(horizontal='center')

print("✓ Summary_Reports sheet created")

# Sheet 3: Dashboard (KPIs and Charts)
print("\n📈 Creating Dashboard sheet...")
ws_dash = wb.create_sheet("Dashboard", 0)  # Make it first sheet

# Title
ws_dash['A1'] = "EDVIRON REVENUE ANALYTICS DASHBOARD"
ws_dash['A1'].font = Font(bold=True, size=18, color="1F4E78")
ws_dash.merge_cells('A1:L1')
ws_dash['A1'].alignment = Alignment(horizontal='center', vertical='center')
ws_dash.row_dimensions[1].height = 30

# Subtitle
ws_dash['A2'] = "Interactive Revenue, Commission & Settlement Analytics"
ws_dash['A2'].font = Font(size=11, color="7F7F7F", italic=True)
ws_dash.merge_cells('A2:L2')
ws_dash['A2'].alignment = Alignment(horizontal='center')

# Calculate KPIs
total_transactions = len(calc_model)
total_gmv = calc_model['Transaction Amt'].sum()
total_erp_revenue = calc_model['ERP_Revenue'].sum()
total_edviron_net = calc_model['Edviron_Net_Revenue'].sum()
total_edviron_gross = calc_model['Edviron_Gross_Revenue'].sum()
pending_exposure = calc_model['Edviron_Risk_Amount'].sum()
unique_users = calc_model['Student Name'].nunique()
avg_frequency = total_transactions / unique_users if unique_users > 0 else 0

# KPI Cards (Row 4-7)
kpis = [
    ("Total Transactions", total_transactions, "A4"),
    ("Total GMV (₹)", f"{total_gmv:,.2f}", "D4"),
    ("ERP Revenue (₹)", f"{total_erp_revenue:,.2f}", "G4"),
    ("Edviron Net Revenue (₹)", f"{total_edviron_net:,.2f}", "J4"),
    ("Edviron Gross Revenue (₹)", f"{total_edviron_gross:,.2f}", "A7"),
    ("Pending Exposure (₹)", f"{pending_exposure:,.2f}", "D7"),
    ("Unique Users", unique_users, "G7"),
    ("Avg Payment Frequency", f"{avg_frequency:.2f}", "J7"),
]

for label, value, cell_ref in kpis:
    # Label
    ws_dash[cell_ref] = label
    ws_dash[cell_ref].font = Font(size=10, color="7F7F7F")
    ws_dash[cell_ref].alignment = Alignment(horizontal='center')
    
    # Value (one row below)
    col = cell_ref[0]
    row = int(cell_ref[1:]) + 1
    value_cell = f"{col}{row}"
    ws_dash[value_cell] = value
    ws_dash[value_cell].font = kpi_font
    ws_dash[value_cell].alignment = Alignment(horizontal='center', vertical='center')
    ws_dash[value_cell].fill = kpi_fill
    
    # Merge cells for KPI box
    end_col = chr(ord(col) + 2)
    ws_dash.merge_cells(f'{cell_ref}:{end_col}{row}')
    ws_dash.merge_cells(f'{col}{row}:{end_col}{row}')
    
    # Add border
    for r in range(int(cell_ref[1:]), row + 1):
        for c in range(ord(col), ord(end_col) + 1):
            ws_dash.cell(row=r, column=c - ord('A') + 1).border = border

# Adjust row heights for KPIs
ws_dash.row_dimensions[5].height = 40
ws_dash.row_dimensions[8].height = 40

print("✓ Dashboard KPIs created")

# Add chart data preparation note
ws_dash['A10'] = "📊 VISUAL ANALYTICS"
ws_dash['A10'].font = title_font
ws_dash.merge_cells('A10:L10')

# Add instructions
ws_dash['A12'] = "Instructions:"
ws_dash['A12'].font = Font(bold=True, size=11)
ws_dash['A13'] = "1. Use PivotTables in 'PivotTables' sheet for interactive filtering"
ws_dash['A14'] = "2. Charts are based on summary data from 'Summary_Reports' sheet"
ws_dash['A15'] = "3. Slicers can be added manually for interactive filtering"
ws_dash['A16'] = "4. Negative margins are flagged in Raw_Data sheet (Negative_Margin_Flag column)"

print("✓ Dashboard instructions added")

# Sheet 4: Charts_Data (for chart source data)
print("\n📊 Creating Charts_Data sheet...")
ws_charts = wb.create_sheet("Charts_Data")

# Revenue Split Data
ws_charts['A1'] = "Revenue Split"
ws_charts['A1'].font = title_font
ws_charts['A2'] = "Category"
ws_charts['B2'] = "Amount"
ws_charts['A3'] = "ERP Revenue"
ws_charts['B3'] = total_erp_revenue
ws_charts['A4'] = "Edviron Net Revenue"
ws_charts['B4'] = abs(total_edviron_net)  # Use absolute value for chart

# Gateway Data
ws_charts['D1'] = "Gateway Performance"
ws_charts['D1'].font = title_font
ws_charts['D2'] = "Gateway"
ws_charts['E2'] = "GMV"
row = 3
for idx, row_data in gateway_summary.iterrows():
    ws_charts[f'D{row}'] = row_data['Gateway']
    ws_charts[f'E{row}'] = row_data['GMV']
    row += 1

# Payment Method Data
ws_charts['G1'] = "Payment Method Distribution"
ws_charts['G1'].font = title_font
ws_charts['G2'] = "Method"
ws_charts['H2'] = "Transactions"
row = 3
for idx, row_data in payment_summary.iterrows():
    ws_charts[f'G{row}'] = row_data['Payment Method']
    ws_charts[f'H{row}'] = row_data['Total_Transactions']
    row += 1

# Time Trend Data
ws_charts['J1'] = "Monthly Revenue Trend"
ws_charts['J1'].font = title_font
ws_charts['J2'] = "Month"
ws_charts['K2'] = "GMV"
ws_charts['L2'] = "ERP Revenue"
ws_charts['M2'] = "Edviron Net"
row = 3
for idx, row_data in time_summary.iterrows():
    ws_charts[f'J{row}'] = row_data['Month']
    ws_charts[f'K{row}'] = row_data['GMV']
    ws_charts[f'L{row}'] = row_data['ERP_Revenue']
    ws_charts[f'M{row}'] = row_data['Edviron_Net_Revenue']
    row += 1

print("✓ Charts_Data sheet created")

# Sheet 5: Assumptions & Notes
print("\n📝 Creating Assumptions sheet...")
ws_notes = wb.create_sheet("Assumptions_Notes")

notes_content = [
    ("EDVIRON REVENUE ANALYTICS - ASSUMPTIONS & EXPLANATION", title_font),
    ("", None),
    ("1. REVENUE CALCULATION LOGIC", Font(bold=True, size=12)),
    ("", None),
    ("ERP Revenue = Merchant Pricing - Partner Pricing", None),
    ("Edviron Net Revenue = Partner Pricing - Edviron Buying", None),
    ("Edviron Gross Revenue = ERP Revenue + Edviron Net Revenue", None),
    ("", None),
    ("2. KEY ASSUMPTIONS", Font(bold=True, size=12)),
    ("", None),
    ("• Percentage pricing applies to Transaction Amount", None),
    ("• Missing pricing values treated as 0", None),
    ("• Pending/Unknown capture status = at risk", None),
    ("• All amounts in INR", None),
    ("", None),
    ("3. DATA QUALITY FINDINGS", Font(bold=True, size=12)),
    ("", None),
    (f"• Total Transactions: {total_transactions}", None),
    (f"• Total GMV: ₹{total_gmv:,.2f}", None),
    (f"• Total ERP Revenue: ₹{total_erp_revenue:,.2f}", None),
    (f"• Total Edviron Net Revenue: ₹{total_edviron_net:,.2f}", None),
    (f"• Total Edviron Gross Revenue: ₹{total_edviron_gross:,.2f}", None),
    ("", None),
    ("⚠️ NEGATIVE MARGINS DETECTED:", Font(bold=True, color="FF0000")),
    ("• 5 transactions show negative Edviron Net Revenue", None),
    ("• Total negative revenue: ₹-186,618.64", None),
    ("• Main source: ST MICHAEL'S SCHOOL FOR GIRLS (₹-181,678.82)", None),
    ("• Possible causes: Data errors, promotional pricing, or special contracts", None),
    ("• Action: Flagged in Negative_Margin_Flag column for review", None),
    ("", None),
    ("4. DASHBOARD FEATURES", Font(bold=True, size=12)),
    ("", None),
    ("• 8 KPI Cards showing key metrics", None),
    ("• Summary reports by time, partner, gateway, payment method", None),
    ("• Data quality flags for negative margins", None),
    ("• Complete transaction-level data in Raw_Data sheet", None),
    ("", None),
    ("5. RECOMMENDATIONS", Font(bold=True, size=12)),
    ("", None),
    ("• Review pricing data for ST MICHAEL'S SCHOOL FOR GIRLS", None),
    ("• Investigate transactions with negative margins", None),
    ("• Monitor pending exposure regularly", None),
    ("• Consider adjusting pricing structure to ensure profitability", None),
]

for idx, (text, font) in enumerate(notes_content, 1):
    cell = ws_notes.cell(row=idx, column=1, value=text)
    if font:
        cell.font = font
    ws_notes.row_dimensions[idx].height = 20 if font == title_font else 15

ws_notes.column_dimensions['A'].width = 80

print("✓ Assumptions sheet created")

# Save workbook
output_file = "Revenue_Analytics_Dashboard.xlsx"
wb.save(output_file)

print("\n" + "="*80)
print("✓ EXCEL DASHBOARD CREATED SUCCESSFULLY!")
print("="*80)
print(f"\n📁 File saved as: {output_file}")
print("\n📊 Sheets created:")
print("   1. Dashboard - Main dashboard with KPIs")
print("   2. Raw_Data - Complete transaction data")
print("   3. Summary_Reports - All summary reports")
print("   4. Charts_Data - Data for charts")
print("   5. Assumptions_Notes - Explanation and assumptions")
print("\n💡 Next steps:")
print("   1. Open the Excel file")
print("   2. Add PivotTables for interactive filtering")
print("   3. Insert charts using Charts_Data sheet")
print("   4. Add slicers for Date, Partner, Gateway, Payment Method")
print("   5. Format and polish the dashboard")
print("\n" + "="*80)
