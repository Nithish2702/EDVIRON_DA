"""
Edviron Revenue Analytics - Data Processing Pipeline
Cleans data, normalizes pricing, calculates revenue metrics
"""
import pandas as pd
import numpy as np
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

class EdvironDataProcessor:
    """Process Edviron transaction data and calculate revenue metrics"""
    
    def __init__(self, file_path):
        """Initialize with data file path"""
        self.file_path = file_path
        self.raw_data = None
        self.clean_data = None
        self.calc_model = None
        
    def load_data(self):
        """Load raw data from CSV"""
        print("="*80)
        print("STEP 1: LOADING RAW DATA")
        print("="*80)
        
        self.raw_data = pd.read_csv(self.file_path)
        print(f"✓ Loaded {len(self.raw_data)} transactions")
        print(f"✓ Columns: {len(self.raw_data.columns)}")
        return self
    
    def clean_data_step(self):
        """Clean and standardize the dataset"""
        print("\n" + "="*80)
        print("STEP 2: DATA CLEANING & NORMALIZATION")
        print("="*80)
        
        df = self.raw_data.copy()
        
        # Create data quality flags
        df['Data_Issue_Flag'] = ''
        
        # 1. Handle missing Transaction Amount
        missing_amt = df['Transaction Amt'].isnull()
        if missing_amt.any():
            df.loc[missing_amt, 'Data_Issue_Flag'] += 'Missing_Amount;'
            print(f"⚠ Found {missing_amt.sum()} rows with missing Transaction Amount")
        
        # 2. Fill missing values with defaults
        df['Transaction Amt'] = df['Transaction Amt'].fillna(0)
        df['Order Amt'] = df['Order Amt'].fillna(0)
        df['Vendor Amount'] = df['Vendor Amount'].replace('NA', 0)
        df['Gateway'] = df['Gateway'].fillna('Unknown')
        df['Payment Method'] = df['Payment Method'].fillna('Unknown')
        df['Status'] = df['Status'].fillna('UNKNOWN')
        df['Capture Status'] = df['Capture Status'].fillna('Unknown')
        
        # 3. Parse date
        df['Date_Parsed'] = pd.to_datetime(df['Date & Time'], format='mixed', errors='coerce')
        df['Date'] = df['Date_Parsed'].dt.date
        df['Month'] = df['Date_Parsed'].dt.to_period('M').astype(str)
        df['Week'] = df['Date_Parsed'].dt.to_period('W').astype(str)
        
        # 4. Standardize pricing fields
        # Merchant Pricing
        df['Merchant_Pricing_Type'] = df['Merchant Pricing Type'].fillna('FLAT').str.upper()
        df['Merchant_Pricing_Rate'] = pd.to_numeric(df['Merchant Pricing'], errors='coerce').fillna(0)
        
        # Partner Pricing
        df['Partner_Pricing_Type'] = df['Partner Pricing Type'].fillna('FLAT').str.upper()
        df['Partner_Pricing_Rate'] = pd.to_numeric(df['Partner Pricing'], errors='coerce').fillna(0)
        
        # Edviron Buying
        df['Edviron_Buying_Type'] = df['Edviron Buying type'].fillna('FLAT').str.upper()
        df['Edviron_Buying_Rate'] = pd.to_numeric(df['Edviron Buying'], errors='coerce').fillna(0)
        
        # 5. Create status flags
        df['Is_Success'] = df['Status'].str.upper() == 'SUCCESS'
        df['Is_Failed'] = df['Status'].str.upper() == 'FAILED'
        df['Is_Pending'] = df['Status'].str.upper().isin(['PENDING', 'UNKNOWN'])
        df['Is_Capture_Pending'] = df['Capture Status'].str.upper().isin(['PENDING', 'UNKNOWN', ''])
        
        self.clean_data = df
        print(f"✓ Data cleaned successfully")
        print(f"✓ Date range: {df['Date'].min()} to {df['Date'].max()}")
        print(f"✓ Unique partners: {df['Institute Name'].nunique()}")
        print(f"✓ Unique gateways: {df['Gateway'].nunique()}")
        
        return self
    
    def calculate_pricing_inr(self):
        """Convert all pricing (Flat/%) to absolute INR values"""
        print("\n" + "="*80)
        print("STEP 3: CONVERTING PRICING TO INR")
        print("="*80)
        
        df = self.clean_data.copy()
        
        # Merchant Pricing INR
        df['Merchant_Pricing_INR'] = df.apply(
            lambda row: row['Merchant_Pricing_Rate'] if row['Merchant_Pricing_Type'] == 'FLAT'
            else (row['Transaction Amt'] * row['Merchant_Pricing_Rate'] / 100),
            axis=1
        )
        
        # Partner Pricing INR
        df['Partner_Pricing_INR'] = df.apply(
            lambda row: row['Partner_Pricing_Rate'] if row['Partner_Pricing_Type'] == 'FLAT'
            else (row['Transaction Amt'] * row['Partner_Pricing_Rate'] / 100),
            axis=1
        )
        
        # Edviron Buying INR
        df['Edviron_Buying_INR'] = df.apply(
            lambda row: row['Edviron_Buying_Rate'] if row['Edviron_Buying_Type'] == 'FLAT'
            else (row['Transaction Amt'] * row['Edviron_Buying_Rate'] / 100),
            axis=1
        )
        
        print(f"✓ Converted Merchant Pricing to INR")
        print(f"✓ Converted Partner Pricing to INR")
        print(f"✓ Converted Edviron Buying to INR")
        
        self.calc_model = df
        return self
    
    def calculate_revenues(self):
        """Calculate all revenue metrics per transaction"""
        print("\n" + "="*80)
        print("STEP 4: CALCULATING REVENUE METRICS")
        print("="*80)
        
        df = self.calc_model.copy()
        
        # Core revenue formulas
        df['ERP_Revenue'] = df['Merchant_Pricing_INR'] - df['Partner_Pricing_INR']
        df['Edviron_Net_Revenue'] = df['Partner_Pricing_INR'] - df['Edviron_Buying_INR']
        df['Edviron_Gross_Revenue'] = df['ERP_Revenue'] + df['Edviron_Net_Revenue']
        
        # Settlement calculations
        df['Amount_Payable_to_ERP'] = df['ERP_Revenue']
        df['Amount_Retained_by_Edviron'] = df['Edviron_Net_Revenue']
        
        # Exposure calculations
        df['ERP_Payable_Outstanding'] = df.apply(
            lambda row: row['Amount_Payable_to_ERP'] if (row['Is_Pending'] or row['Is_Capture_Pending']) else 0,
            axis=1
        )
        
        df['Edviron_Risk_Amount'] = df.apply(
            lambda row: row['Transaction Amt'] if row['Is_Pending'] else 0,
            axis=1
        )
        
        # Flag negative margins (data quality issues)
        df['Negative_Margin_Flag'] = ''
        df.loc[df['ERP_Revenue'] < 0, 'Negative_Margin_Flag'] += 'Negative_ERP_Revenue;'
        df.loc[df['Edviron_Net_Revenue'] < 0, 'Negative_Margin_Flag'] += 'Negative_Edviron_Net;'
        
        print(f"✓ Calculated ERP Revenue")
        print(f"✓ Calculated Edviron Net Revenue")
        print(f"✓ Calculated Edviron Gross Revenue")
        print(f"✓ Calculated Settlement & Exposure metrics")
        
        # Summary stats
        print(f"\n📊 Revenue Summary:")
        print(f"   Total ERP Revenue: ₹{df['ERP_Revenue'].sum():,.2f}")
        print(f"   Total Edviron Net Revenue: ₹{df['Edviron_Net_Revenue'].sum():,.2f}")
        print(f"   Total Edviron Gross Revenue: ₹{df['Edviron_Gross_Revenue'].sum():,.2f}")
        
        negative_margins = (df['Negative_Margin_Flag'] != '').sum()
        if negative_margins > 0:
            print(f"\n⚠ Warning: {negative_margins} transactions with negative margins")
        
        self.calc_model = df
        return self
    
    def save_outputs(self):
        """Save processed data to files"""
        print("\n" + "="*80)
        print("STEP 5: SAVING OUTPUTS")
        print("="*80)
        
        # Save clean data
        self.clean_data.to_csv('Clean_Data.csv', index=False)
        print(f"✓ Saved Clean_Data.csv")
        
        # Save calculation model
        self.calc_model.to_csv('Calc_Model.csv', index=False)
        print(f"✓ Saved Calc_Model.csv")
        
        # Save to Excel with multiple sheets
        with pd.ExcelWriter('Revenue_Analytics_Processed.xlsx', engine='openpyxl') as writer:
            self.raw_data.to_excel(writer, sheet_name='Raw_Data', index=False)
            self.clean_data.to_excel(writer, sheet_name='Clean_Data', index=False)
            self.calc_model.to_excel(writer, sheet_name='Calc_Model', index=False)
        
        print(f"✓ Saved Revenue_Analytics_Processed.xlsx")
        
        return self
    
    def generate_summary_stats(self):
        """Generate summary statistics"""
        print("\n" + "="*80)
        print("SUMMARY STATISTICS")
        print("="*80)
        
        df = self.calc_model
        
        print(f"\n📈 Transaction Metrics:")
        print(f"   Total Transactions: {len(df):,}")
        print(f"   Successful Transactions: {df['Is_Success'].sum():,}")
        print(f"   Failed Transactions: {df['Is_Failed'].sum():,}")
        print(f"   Pending Transactions: {df['Is_Pending'].sum():,}")
        print(f"   Success Rate: {(df['Is_Success'].sum() / len(df) * 100):.2f}%")
        
        print(f"\n💰 Financial Metrics:")
        print(f"   Total GMV: ₹{df['Transaction Amt'].sum():,.2f}")
        print(f"   Total ERP Revenue: ₹{df['ERP_Revenue'].sum():,.2f}")
        print(f"   Total Edviron Net Revenue: ₹{df['Edviron_Net_Revenue'].sum():,.2f}")
        print(f"   Total Edviron Gross Revenue: ₹{df['Edviron_Gross_Revenue'].sum():,.2f}")
        print(f"   Pending Exposure: ₹{df['Edviron_Risk_Amount'].sum():,.2f}")
        
        print(f"\n👥 User Metrics:")
        print(f"   Unique Students: {df['Student Name'].nunique():,}")
        print(f"   Avg Transactions per Student: {len(df) / df['Student Name'].nunique():.2f}")
        
        print(f"\n🏦 Gateway Distribution:")
        gateway_dist = df['Gateway'].value_counts()
        for gateway, count in gateway_dist.items():
            print(f"   {gateway}: {count:,} ({count/len(df)*100:.1f}%)")
        
        print(f"\n💳 Payment Method Distribution:")
        method_dist = df['Payment Method'].value_counts()
        for method, count in method_dist.items():
            print(f"   {method}: {count:,} ({count/len(df)*100:.1f}%)")
        
        return self


# Main execution
if __name__ == "__main__":
    print("\n" + "="*80)
    print("EDVIRON REVENUE ANALYTICS - DATA PROCESSING")
    print("="*80)
    
    # Process data
    processor = EdvironDataProcessor('Commission Report File 1 (1).xlsx - AKIRA.csv')
    processor.load_data() \
             .clean_data_step() \
             .calculate_pricing_inr() \
             .calculate_revenues() \
             .save_outputs() \
             .generate_summary_stats()
    
    print("\n" + "="*80)
    print("✓ PROCESSING COMPLETE!")
    print("="*80)
    print("\nGenerated files:")
    print("  1. Clean_Data.csv - Cleaned and standardized data")
    print("  2. Calc_Model.csv - With all revenue calculations")
    print("  3. Revenue_Analytics_Processed.xlsx - Multi-sheet Excel file")
    print("\nNext step: Import Calc_Model.csv into Power BI")
