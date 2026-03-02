# Excel Dashboard Setup Guide - Edviron Revenue Analytics

## 📋 Overview
This guide will help you create an impressive, interactive Excel dashboard with PivotTables, charts, slicers, and VBA macros.

---

## 🚀 STEP 1: Generate the Base Excel File

Run the Python script to create the base dashboard:

```bash
python create_excel_dashboard.py
```

This creates `Revenue_Analytics_Dashboard.xlsx` with:
- Dashboard sheet with 8 KPIs
- Raw_Data sheet with all transactions
- Summary_Reports sheet with all reports
- Charts_Data sheet for chart sources
- Assumptions_Notes sheet with documentation

---

## 📊 STEP 2: Add Interactive Charts

### Chart 1: Revenue Split (Pie Chart)

1. Go to **Dashboard** sheet
2. Click **Insert** → **Charts** → **Pie Chart**
3. Right-click chart → **Select Data**
4. Data range: Go to **Charts_Data** sheet, select `A2:B4`
5. Position chart at cell `A18`
6. Format:
   - Chart Title: "Revenue Split: ERP vs Edviron"
   - Add data labels (percentage)
   - Resize to 6 columns × 15 rows

### Chart 2: Monthly Revenue Trend (Line Chart)

1. Go to **Dashboard** sheet
2. Click **Insert** → **Charts** → **Line Chart**
3. Right-click chart → **Select Data**
4. Data range: Go to **Charts_Data** sheet, select `J2:M15` (adjust based on months)
5. Position chart at cell `G18`
6. Format:
   - Chart Title: "Monthly Revenue Trend"
   - X-axis: Month
   - Y-axis: Amount (₹)
   - Legend: Bottom
   - Resize to 6 columns × 15 rows

### Chart 3: Gateway Performance (Bar Chart)

1. Go to **Dashboard** sheet
2. Click **Insert** → **Charts** → **Bar Chart** (Horizontal)
3. Right-click chart → **Select Data**
4. Data range: Go to **Charts_Data** sheet, select `D2:E4`
5. Position chart at cell `A35`
6. Format:
   - Chart Title: "GMV by Gateway"
   - Add data labels
   - Resize to 6 columns × 12 rows

### Chart 4: Payment Method Distribution (Donut Chart)

1. Go to **Dashboard** sheet
2. Click **Insert** → **Charts** → **Doughnut Chart**
3. Right-click chart → **Select Data**
4. Data range: Go to **Charts_Data** sheet, select `G2:H5`
5. Position chart at cell `G35`
6. Format:
   - Chart Title: "Transaction Volume by Payment Method"
   - Add data labels (percentage)
   - Resize to 6 columns × 12 rows

---

## 🎛️ STEP 3: Create PivotTables for Interactive Analysis

### PivotTable 1: Time-Based Analysis

1. Go to **Raw_Data** sheet
2. Select all data (Ctrl+A)
3. **Insert** → **PivotTable**
4. Create in **New Worksheet**, rename sheet to "PivotTables"
5. Configure:
   - **Rows**: Month
   - **Values**: 
     - Count of Order ID (rename to "Total Transactions")
     - Sum of Transaction Amt (rename to "GMV")
     - Sum of ERP_Revenue
     - Sum of Edviron_Net_Revenue
     - Sum of Edviron_Gross_Revenue
6. Format all currency values with ₹ symbol

### PivotTable 2: Partner Performance

1. In same **PivotTables** sheet, below first PivotTable
2. **Insert** → **PivotTable** from Raw_Data
3. Configure:
   - **Rows**: Institute Name
   - **Values**:
     - Count of Order ID
     - Sum of Transaction Amt
     - Sum of ERP_Revenue
     - Sum of Edviron_Net_Revenue
     - Sum of Edviron_Gross_Revenue
4. Sort by GMV descending

### PivotTable 3: Gateway Analysis

1. Create another PivotTable
2. Configure:
   - **Rows**: Gateway
   - **Values**:
     - Count of Order ID
     - Sum of Transaction Amt
     - Count of Is_Success (rename to "Successful")
     - Count of Is_Failed (rename to "Failed")
3. Add calculated field for Success Rate %

### PivotTable 4: Payment Method Analysis

1. Create another PivotTable
2. Configure:
   - **Rows**: Payment Method
   - **Values**:
     - Count of Order ID
     - Sum of Transaction Amt
     - Sum of ERP_Revenue
     - Sum of Edviron_Net_Revenue

---

## 🎚️ STEP 4: Add Slicers for Interactive Filtering

### Add Slicers to PivotTables

1. Click any PivotTable
2. **PivotTable Analyze** → **Insert Slicer**
3. Select:
   - ☑ Date (or Month)
   - ☑ Institute Name
   - ☑ Gateway
   - ☑ Payment Method
4. Click OK

### Connect Slicers to All PivotTables

1. Right-click each slicer
2. **Report Connections**
3. Check all PivotTables
4. Click OK

### Format Slicers

1. Select slicer
2. **Slicer** tab → **Slicer Styles**
3. Choose a professional style
4. Arrange slicers at top of PivotTables sheet

---

## 🎨 STEP 5: Add Conditional Formatting

### Highlight Negative Margins

1. Go to **Raw_Data** sheet
2. Select column `Edviron_Net_Revenue`
3. **Home** → **Conditional Formatting** → **Highlight Cell Rules** → **Less Than**
4. Enter: 0
5. Format: Light Red Fill with Dark Red Text

### Highlight High-Value Transactions

1. Select column `Transaction Amt`
2. **Conditional Formatting** → **Color Scales**
3. Choose Green-Yellow-Red scale

### Data Bars for Revenue

1. Select column `ERP_Revenue`
2. **Conditional Formatting** → **Data Bars**
3. Choose Blue Data Bar

---

## 🔧 STEP 6: Add VBA Macros (Optional but Impressive!)

### Macro 1: Refresh All Data

1. Press **Alt+F11** to open VBA Editor
2. **Insert** → **Module**
3. Paste this code:

```vba
Sub RefreshAllData()
    '
    ' Refresh all PivotTables and Charts
    '
    Dim ws As Worksheet
    Dim pt As PivotTable
    
    Application.ScreenUpdating = False
    
    ' Refresh all PivotTables
    For Each ws In ThisWorkbook.Worksheets
        For Each pt In ws.PivotTables
            pt.RefreshTable
        Next pt
    Next ws
    
    ' Refresh all charts
    For Each ws In ThisWorkbook.Worksheets
        ws.ChartObjects.Refresh
    Next ws
    
    Application.ScreenUpdating = True
    
    MsgBox "All data refreshed successfully!", vbInformation, "Refresh Complete"
End Sub
```

4. Save and close VBA Editor

### Macro 2: Reset All Filters

```vba
Sub ResetAllFilters()
    '
    ' Clear all slicer selections
    '
    Dim ws As Worksheet
    Dim sc As SlicerCache
    
    Application.ScreenUpdating = False
    
    For Each sc In ThisWorkbook.SlicerCaches
        sc.ClearManualFilter
    Next sc
    
    Application.ScreenUpdating = True
    
    MsgBox "All filters reset!", vbInformation, "Reset Complete"
End Sub
```

### Macro 3: Export Dashboard to PDF

```vba
Sub ExportDashboardToPDF()
    '
    ' Export Dashboard sheet to PDF
    '
    Dim ws As Worksheet
    Dim filePath As String
    
    Set ws = ThisWorkbook.Worksheets("Dashboard")
    
    filePath = ThisWorkbook.Path & "\Revenue_Analytics_Dashboard.pdf"
    
    ws.ExportAsFixedFormat Type:=xlTypePDF, _
        Filename:=filePath, _
        Quality:=xlQualityStandard, _
        IncludeDocProperties:=True, _
        IgnorePrintAreas:=False, _
        OpenAfterPublish:=True
    
    MsgBox "Dashboard exported to PDF!", vbInformation, "Export Complete"
End Sub
```

### Add Buttons for Macros

1. Go to **Dashboard** sheet
2. **Developer** tab → **Insert** → **Button (Form Control)**
3. Draw button on sheet
4. Assign macro (e.g., RefreshAllData)
5. Right-click button → **Edit Text** → "Refresh Data"
6. Repeat for other macros

**Note:** If Developer tab is not visible:
- **File** → **Options** → **Customize Ribbon**
- Check **Developer** box

---

## 📐 STEP 7: Format the Dashboard

### Color Scheme

Use consistent colors:
- Primary: #366092 (Dark Blue)
- Secondary: #1F4E78 (Navy)
- Accent: #E7E6E6 (Light Gray)
- Alert: #FF0000 (Red for negative values)

### Font Scheme

- Titles: Calibri Bold, 14-18pt
- Headers: Calibri Bold, 11pt
- Body: Calibri, 10pt
- KPIs: Calibri Bold, 20pt

### Alignment

1. Select all KPI cards
2. **Home** → **Alignment** → **Center**
3. Adjust row heights for visual balance

### Borders

1. Add borders to KPI cards
2. Use **All Borders** for tables
3. Use **Thick Box Border** for chart areas

---

## 🎯 STEP 8: Add Data Validation & Dropdowns

### Add Date Range Selector

1. Go to **Dashboard** sheet
2. Cell `B12`: "Select Date Range:"
3. Cell `C12`: Create dropdown
   - **Data** → **Data Validation**
   - Allow: List
   - Source: `All,2025-01,2025-02,2025-03,...` (list all months)

### Link Dropdown to Filter

Use VBA to link dropdown to slicer:

```vba
Private Sub Worksheet_Change(ByVal Target As Range)
    If Target.Address = "$C$12" Then
        ' Update slicer based on dropdown selection
        Dim sc As SlicerCache
        Set sc = ThisWorkbook.SlicerCaches("Slicer_Month")
        
        If Target.Value = "All" Then
            sc.ClearManualFilter
        Else
            sc.SlicerItems(Target.Value).Selected = True
        End If
    End If
End Sub
```

---

## 📊 STEP 9: Create Summary Dashboard Page

### Layout Structure

```
┌─────────────────────────────────────────────────────────┐
│         EDVIRON REVENUE ANALYTICS DASHBOARD             │
│    Interactive Revenue, Commission & Settlement         │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  [KPI 1]  [KPI 2]  [KPI 3]  [KPI 4]                   │
│  [KPI 5]  [KPI 6]  [KPI 7]  [KPI 8]                   │
│                                                         │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  [Revenue Split Chart]    [Time Trend Chart]           │
│                                                         │
│  [Gateway Chart]          [Payment Method Chart]       │
│                                                         │
├─────────────────────────────────────────────────────────┤
│  [Refresh] [Reset Filters] [Export PDF]                │
└─────────────────────────────────────────────────────────┘
```

---

## ✅ STEP 10: Final Touches

### Protect Sheets

1. **Review** → **Protect Sheet**
2. Allow: Select unlocked cells, Use PivotTable reports
3. Password protect (optional)

### Add Instructions Sheet

1. Create new sheet: "Instructions"
2. Add user guide:
   - How to use slicers
   - How to refresh data
   - How to interpret KPIs
   - Contact information

### Test Interactivity

1. Test all slicers
2. Verify charts update with filters
3. Test macro buttons
4. Check all formulas

### Save as Macro-Enabled

1. **File** → **Save As**
2. File type: **Excel Macro-Enabled Workbook (.xlsm)**
3. Filename: `Revenue_Analytics_Dashboard.xlsm`

---

## 🎥 STEP 11: Prepare for Submission

### Screenshots to Take

1. Full dashboard view
2. Dashboard with date filter applied
3. Dashboard with partner filter applied
4. PivotTables sheet with slicers
5. Each chart close-up
6. Negative margins highlighted in data

### Video Walkthrough Content

1. **Introduction** (30 sec)
   - Project overview
   - Dashboard purpose

2. **KPI Explanation** (60 sec)
   - Explain each KPI
   - Highlight negative revenue issue

3. **Interactive Features** (90 sec)
   - Demonstrate slicers
   - Show how charts update
   - Use macro buttons

4. **Data Quality** (30 sec)
   - Show negative margin flags
   - Explain findings

5. **Insights** (30 sec)
   - Key findings
   - Recommendations

---

## 🎨 Advanced Features (Bonus Points!)

### Add Sparklines

1. In Dashboard, add mini trend charts next to KPIs
2. **Insert** → **Sparklines** → **Line**
3. Data range: Monthly values from time summary

### Add Timeline Slicer

1. Click PivotTable
2. **Insert** → **Timeline**
3. Select Date field
4. Format and position

### Add Custom Number Formats

For currency:
```
₹#,##0.00;[Red]-₹#,##0.00
```

For percentages:
```
0.00%;[Red]-0.00%
```

### Add Hyperlinks

Link Dashboard to other sheets:
1. Create text: "View Detailed Reports →"
2. Right-click → **Hyperlink**
3. Link to Summary_Reports sheet

---

## 📝 Checklist Before Submission

- [ ] All 8 KPIs present and formatted
- [ ] All 4 charts present and labeled
- [ ] PivotTables created and working
- [ ] Slicers added and connected
- [ ] Conditional formatting applied
- [ ] VBA macros working (if added)
- [ ] Macro buttons functional
- [ ] Negative margins highlighted
- [ ] Assumptions sheet complete
- [ ] File saved as .xlsm
- [ ] No password protection on VBA
- [ ] Screenshots taken
- [ ] Video recorded
- [ ] File size reasonable (< 50 MB)

---

## 🆘 Troubleshooting

### Charts not updating with slicers
**Solution:** Charts must be based on PivotTables or use dynamic ranges

### Macros not working
**Solution:** Enable macros: File → Options → Trust Center → Enable all macros

### Slicers not affecting all PivotTables
**Solution:** Right-click slicer → Report Connections → Check all

### File size too large
**Solution:** Remove unused data, compress images, save as binary (.xlsb)

---

## 🎯 What Makes This Dashboard Impressive

✅ **Professional Design** - Clean layout, consistent colors
✅ **Interactive** - Slicers, PivotTables, dynamic charts
✅ **Automated** - VBA macros for refresh and export
✅ **Data Quality** - Flags issues, highlights problems
✅ **Business Insights** - Clear KPIs, actionable findings
✅ **Well-Documented** - Assumptions, instructions included
✅ **User-Friendly** - Easy to navigate and understand

---

**Good luck with your Excel dashboard!** 🚀

This will be more impressive than a basic Power BI dashboard because it shows:
- Advanced Excel skills
- VBA programming ability
- Data analysis expertise
- Business acumen
- Attention to detail
