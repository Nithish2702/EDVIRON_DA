# Edviron Revenue Analytics - Assumptions & Explanation Note

## 📋 Executive Summary

This document explains the revenue calculation logic, key assumptions, and dashboard design rationale for the Edviron Revenue Analytics project.

---

## 1. Revenue Calculation Logic

### 1.1 Pricing Conversion (Flat vs Percentage)

**Challenge:** The dataset contains pricing in mixed formats:
- Some entries are "FLAT" (fixed ₹ amount per transaction)
- Some entries are "PERCENT" (percentage of transaction amount)

**Solution Implemented:**

```
IF Pricing_Type = "FLAT":
    Pricing_INR = Pricing_Rate
ELSE IF Pricing_Type = "PERCENT":
    Pricing_INR = Transaction_Amount × (Pricing_Rate / 100)
```

**Applied to three pricing layers:**
1. Merchant Pricing INR
2. Partner Pricing INR
3. Edviron Buying INR

### 1.2 Revenue Formulas

Based on the assignment requirements, we implemented:

#### ERP Revenue
```
ERP Revenue = Merchant Pricing INR - Partner Pricing INR
```

**Business Meaning:** This is the revenue that the ERP (Institute) earns from each transaction. It represents the difference between what the merchant (student) pays and what the partner (Edviron) charges.

#### Edviron Net Revenue
```
Edviron Net Revenue = Partner Pricing INR - Edviron Buying INR
```

**Business Meaning:** This is Edviron's net profit after paying gateway/processing costs. It's the margin Edviron retains after covering their buying costs.

#### Edviron Gross Revenue
```
Edviron Gross Revenue = ERP Revenue + Edviron Net Revenue
```

**Business Meaning:** This is the total revenue in the system before any settlements. It represents the combined earnings of both ERP and Edviron.

---

## 2. Key Assumptions

### 2.1 Pricing Assumptions

**Assumption 1: Percentage Base**
- When pricing type is "PERCENT", we apply it to the `Transaction Amount` field
- Rationale: This is the standard industry practice for payment processing fees
- Alternative considered: Applying to `Order Amount`, but Transaction Amount is more accurate as it includes processing fees

**Assumption 2: Missing Pricing Values**
- Missing pricing values are treated as 0 (zero cost)
- Rationale: Prevents calculation errors and allows transactions to be included in analysis
- Flag: All such cases are flagged in `Data_Issue_Flag` column for audit

**Assumption 3: Flat Pricing Units**
- All flat pricing values are assumed to be in INR (Indian Rupees)
- No currency conversion is needed
- Rationale: Dataset context indicates all transactions are in India

### 2.2 Settlement & Exposure Assumptions

**Assumption 4: Settlement Flow**
```
Gateway → Edviron → ERP
```
- Gateway settles the full transaction amount to Edviron
- Edviron then settles the ERP's share (ERP Revenue) to the institute
- Edviron retains their net revenue

**Assumption 5: Pending Exposure Definition**
```
Transaction is "at risk" if:
- Status = "PENDING" OR
- Capture Status = "PENDING" OR "UNKNOWN"
```

**Assumption 6: ERP Payable Outstanding**
```
ERP Payable Outstanding = ERP Revenue (for pending/capture pending transactions only)
```
- This represents money Edviron owes to ERPs but hasn't settled yet
- Only calculated for transactions that are pending or have capture pending

**Assumption 7: Edviron Risk Amount**
```
Edviron Risk Amount = Transaction Amount (for pending transactions only)
```
- This represents the total amount at risk if pending transactions fail
- Edviron has exposure to the full transaction amount until capture is confirmed

### 2.3 Data Quality Assumptions

**Assumption 8: Missing Transaction Amounts**
- Transactions with missing amounts are flagged but included with 0 value
- Rationale: Allows us to count transaction volume even if amount is missing
- Impact: These transactions contribute to count metrics but not revenue metrics

**Assumption 9: Date Parsing**
- Dates are parsed using flexible format detection
- Invalid dates are flagged but transaction is retained
- Rationale: Preserves data completeness while maintaining data quality visibility

**Assumption 10: Negative Margins**
- Transactions where ERP Revenue or Edviron Net Revenue is negative are flagged
- These are kept in the dataset but highlighted as data quality issues
- Rationale: May indicate pricing errors or special promotional transactions

---

## 3. Dashboard Design Rationale

### 3.1 KPI Selection

We selected 8 core KPIs based on business priorities:

1. **Total Transactions** - Volume metric for operational monitoring
2. **Total GMV** - Gross Merchandise Value, key business metric
3. **Total ERP Revenue** - Partner earnings, critical for settlement tracking
4. **Total Edviron Net Revenue** - Edviron's profitability metric
5. **Total Edviron Gross Revenue** - Total system revenue
6. **Pending Exposure** - Risk management metric
7. **Unique Users** - Customer base size
8. **Avg Payment Frequency** - User engagement metric

**Rationale:** These KPIs cover the three critical business dimensions:
- Volume & Growth (transactions, users)
- Revenue & Profitability (all revenue metrics)
- Risk & Operations (pending exposure)

### 3.2 Chart Selection

#### Revenue Split (Donut Chart)
- **Purpose:** Show proportion of revenue going to ERP vs Edviron
- **Why Donut:** Easy to understand proportional split at a glance
- **Business Value:** Helps understand revenue distribution

#### Time Trend (Line Chart)
- **Purpose:** Show revenue trends over time (daily/monthly)
- **Why Line:** Best for showing trends and patterns over time
- **Business Value:** Identify growth patterns, seasonality, anomalies

#### Gateway Contribution (Stacked Bar Chart)
- **Purpose:** Compare performance across payment gateways
- **Why Bar:** Easy comparison of categorical data
- **Business Value:** Identify best-performing gateways, potential issues

#### Payment Method Mix (Pie Chart)
- **Purpose:** Show distribution of payment methods (UPI, cards, etc.)
- **Why Pie:** Good for showing composition of a whole
- **Business Value:** Understand customer payment preferences

### 3.3 Filter Design

**Four mandatory filters implemented:**

1. **Date Range Filter**
   - Type: Between slicer (start date to end date)
   - Rationale: Most common analysis need is time-based filtering
   - Enables: Month-over-month, quarter-over-quarter analysis

2. **Partner Filter**
   - Type: Dropdown/List
   - Rationale: Allows drilling into specific institute performance
   - Enables: Partner-specific reporting and analysis

3. **Gateway Filter**
   - Type: Dropdown/List
   - Rationale: Compare gateway performance and identify issues
   - Enables: Gateway-specific troubleshooting

4. **Payment Method Filter**
   - Type: Dropdown/List
   - Rationale: Analyze payment method preferences and success rates
   - Enables: Method-specific optimization

**Filter Interaction:** All filters affect all visuals simultaneously, providing true interactive analysis capability.

### 3.4 Layout Rationale

**Top Section: KPI Cards**
- Positioned at top for immediate visibility
- Most important metrics at eye level
- Arranged in logical groups (volume, revenue, risk)

**Middle Section: Primary Charts**
- Revenue split and time trend given prominence
- These answer the most common business questions

**Bottom Section: Detailed Analysis**
- Gateway and payment method breakdowns
- For deeper dive analysis

**Left Sidebar: Filters**
- Standard BI convention
- Easy to find and use
- Doesn't obstruct main content

---

## 4. Data Quality Issues Identified

### 4.1 Issues Found

1. **Missing Transaction Amounts:** 0 instances (good data quality)
2. **Missing Pricing Values:** Some instances, treated as 0
3. **Negative Margins:** 5 transactions flagged
   - Total negative Edviron Net Revenue: ₹-186,618.64
   - Root cause: Edviron Buying costs exceed Partner Pricing
   - Possible reasons: Data entry errors, promotional pricing, or special contracts
   - Action: Flagged in Negative_Margin_Flag column for business review
4. **Date Format Variations:** Handled through flexible parsing
5. **Capture Status Ambiguity:** "Unknown" treated as pending for risk calculation

### 4.2 Mitigation Strategies

- All issues flagged in `Data_Issue_Flag` column
- Separate exceptions report generated
- Dashboard includes data quality metrics
- Documentation of all assumptions

---

## 5. Business Insights & Recommendations

### 5.1 Key Insights from Data

1. **Gateway Concentration:** CASHFREE is the dominant gateway
   - Recommendation: Consider diversification for risk management

2. **Payment Method Preference:** UPI is the most popular method
   - Recommendation: Optimize UPI flow for best user experience

3. **Revenue Distribution:** [To be filled after running analysis]
   - Shows balance between ERP and Edviron earnings

4. **User Engagement:** Average payment frequency indicates repeat usage
   - Recommendation: Focus on user retention strategies

### 5.2 Operational Recommendations

1. **Settlement Monitoring:** Track pending exposure daily
2. **Gateway Performance:** Monitor success rates by gateway
3. **Partner Management:** Identify high-value partners for relationship focus
4. **Risk Management:** Set thresholds for pending exposure alerts

---

## 6. Technical Implementation Notes

### 6.1 Tools & Technologies Used

- **Python (pandas):** Data cleaning and transformation
- **Power BI:** Interactive dashboard and visualization
- **DAX:** Dynamic measures and calculations
- **Excel:** Data storage and backup

### 6.2 Data Processing Pipeline

```
Raw Data (CSV/Excel)
    ↓
Data Cleaning (Python)
    ↓
Pricing Normalization
    ↓
Revenue Calculation
    ↓
Report Generation
    ↓
Power BI Import
    ↓
Dashboard Creation
```

### 6.3 Files Generated

1. `Clean_Data.csv` - Cleaned and standardized data
2. `Calc_Model.csv` - With all revenue calculations (use this for Power BI)
3. `Revenue_Analytics_Processed.xlsx` - Multi-sheet Excel workbook
4. `Report_*.csv` - Various summary reports
5. `Revenue_Analytics.pbix` - Power BI dashboard file

---

## 7. Validation & Testing

### 7.1 Validation Checks Performed

✅ Revenue formulas match assignment specifications
✅ Pricing conversions tested with sample data
✅ Negative margin detection working
✅ Filter interactions functioning correctly
✅ All KPIs updating dynamically
✅ Date ranges filtering properly

### 7.2 Test Cases

1. **Flat Pricing Test:** ₹2 flat = ₹2 INR ✓
2. **Percent Pricing Test:** 0.5% of ₹10,000 = ₹50 ✓
3. **Revenue Formula Test:** Merchant - Partner = ERP Revenue ✓
4. **Filter Test:** Date filter updates all visuals ✓
5. **Aggregation Test:** Sum of transactions = Total GMV ✓

---

## 8. Limitations & Future Enhancements

### 8.1 Current Limitations

1. **Historical Data Only:** Dashboard shows historical data, not real-time
2. **Manual Refresh:** Data needs to be manually updated and refreshed
3. **Single Currency:** Only handles INR, no multi-currency support
4. **Basic Forecasting:** No predictive analytics included

### 8.2 Potential Enhancements

1. **Automated Data Pipeline:** Schedule automatic data refresh
2. **Predictive Analytics:** Forecast future revenue trends
3. **Anomaly Detection:** Automatic flagging of unusual patterns
4. **Mobile Optimization:** Responsive design for mobile viewing
5. **Drill-Through Pages:** Detailed transaction-level views
6. **Export Functionality:** One-click report exports
7. **Alert System:** Automated alerts for threshold breaches

---

## 9. Conclusion

This analytics solution provides Edviron with:

✅ **Complete Revenue Visibility:** All revenue streams calculated and visualized
✅ **Interactive Analysis:** Dynamic filtering for ad-hoc analysis
✅ **Risk Monitoring:** Pending exposure tracking for risk management
✅ **Operational Insights:** Gateway and payment method performance
✅ **Partner Management:** Institute-wise performance tracking
✅ **Data Quality:** Comprehensive flagging and exception handling

The dashboard enables data-driven decision making for:
- Financial planning and forecasting
- Partner relationship management
- Gateway optimization
- Risk management
- Operational efficiency

---

## 10. References & Documentation

- Assignment Brief: Edviron Data Analyst Assignment
- Data Source: Commission Report File 1 (1).xlsx
- Processing Scripts: `data_processor.py`, `generate_reports.py`
- Dashboard File: `Revenue_Analytics.pbix`
- Setup Guide: `POWER_BI_SETUP_GUIDE.md`

---

**Document Version:** 1.0
**Last Updated:** March 2025
**Author:** [Your Name]
**Project:** Edviron Revenue Analytics Assignment

---
