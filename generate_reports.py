"""
Generate summary reports for Edviron Revenue Analytics
"""
import pandas as pd
import numpy as np

def generate_all_reports():
    """Generate all required reports"""
    
    print("="*80)
    print("GENERATING REPORTS")
    print("="*80)
    
    # Load calculated data
    df = pd.read_csv('Calc_Model.csv')
    df['Date_Parsed'] = pd.to_datetime(df['Date_Parsed'])
    
    # Report 1: Daily/Weekly/Monthly Revenue Summary
    print("\n📅 Report 1: Time-based Revenue Summary")
    print("-"*80)
    
    time_summary = df.groupby('Month').agg({
        'Order ID': 'count',
        'Transaction Amt': 'sum',
        'ERP_Revenue': 'sum',
        'Edviron_Net_Revenue': 'sum',
        'Edviron_Gross_Revenue': 'sum',
        'Student Name': 'nunique',
        'Is_Success': 'sum'
    }).rename(columns={
        'Order ID': 'Total_Transactions',
        'Transaction Amt': 'GMV',
        'Student Name': 'Unique_Users',
        'Is_Success': 'Successful_Transactions'
    })
    
    time_summary['Success_Rate_%'] = (time_summary['Successful_Transactions'] / time_summary['Total_Transactions'] * 100).round(2)
    time_summary.to_csv('Report_Time_Summary.csv')
    print(time_summary)
    print("\n✓ Saved to Report_Time_Summary.csv")
    
    # Report 2: Partner-wise Performance
    print("\n🏢 Report 2: Partner-wise Performance")
    print("-"*80)
    
    partner_summary = df.groupby('Institute Name').agg({
        'Order ID': 'count',
        'Transaction Amt': 'sum',
        'ERP_Revenue': 'sum',
        'Edviron_Net_Revenue': 'sum',
        'Edviron_Gross_Revenue': 'sum',
        'Student Name': 'nunique',
        'Is_Success': 'sum'
    }).rename(columns={
        'Order ID': 'Total_Transactions',
        'Transaction Amt': 'GMV',
        'Student Name': 'Unique_Users',
        'Is_Success': 'Successful_Transactions'
    })
    
    partner_summary['Avg_Transaction_Value'] = (partner_summary['GMV'] / partner_summary['Total_Transactions']).round(2)
    partner_summary['ERP_Take_Rate_%'] = (partner_summary['ERP_Revenue'] / partner_summary['GMV'] * 100).round(4)
    partner_summary['Edviron_Take_Rate_%'] = (partner_summary['Edviron_Net_Revenue'] / partner_summary['GMV'] * 100).round(4)
    
    partner_summary = partner_summary.sort_values('GMV', ascending=False)
    partner_summary.to_csv('Report_Partner_Performance.csv')
    print(partner_summary)
    print("\n✓ Saved to Report_Partner_Performance.csv")
    
    # Report 3: Gateway & Payment Method Analysis
    print("\n🏦 Report 3: Gateway Analysis")
    print("-"*80)
    
    gateway_summary = df.groupby('Gateway').agg({
        'Order ID': 'count',
        'Transaction Amt': 'sum',
        'ERP_Revenue': 'sum',
        'Edviron_Net_Revenue': 'sum',
        'Is_Success': 'sum',
        'Is_Failed': 'sum'
    }).rename(columns={
        'Order ID': 'Total_Transactions',
        'Transaction Amt': 'GMV',
        'Is_Success': 'Successful',
        'Is_Failed': 'Failed'
    })
    
    gateway_summary['Success_Rate_%'] = (gateway_summary['Successful'] / gateway_summary['Total_Transactions'] * 100).round(2)
    gateway_summary.to_csv('Report_Gateway_Analysis.csv')
    print(gateway_summary)
    print("\n✓ Saved to Report_Gateway_Analysis.csv")
    
    print("\n💳 Report 4: Payment Method Analysis")
    print("-"*80)
    
    method_summary = df.groupby('Payment Method').agg({
        'Order ID': 'count',
        'Transaction Amt': 'sum',
        'ERP_Revenue': 'sum',
        'Edviron_Net_Revenue': 'sum',
        'Is_Success': 'sum'
    }).rename(columns={
        'Order ID': 'Total_Transactions',
        'Transaction Amt': 'GMV',
        'Is_Success': 'Successful'
    })
    
    method_summary['Success_Rate_%'] = (method_summary['Successful'] / method_summary['Total_Transactions'] * 100).round(2)
    method_summary.to_csv('Report_Payment_Method_Analysis.csv')
    print(method_summary)
    print("\n✓ Saved to Report_Payment_Method_Analysis.csv")
    
    # Report 5: Pending vs Settled Exposure
    print("\n⚠️  Report 5: Pending vs Settled Exposure")
    print("-"*80)
    
    exposure_summary = df.groupby(['Institute Name', 'Gateway']).agg({
        'Is_Capture_Pending': 'sum',
        'ERP_Payable_Outstanding': 'sum',
        'Edviron_Risk_Amount': 'sum',
        'Transaction Amt': 'sum'
    }).rename(columns={
        'Is_Capture_Pending': 'Capture_Pending_Count',
        'Transaction Amt': 'Total_GMV'
    })
    
    exposure_summary = exposure_summary[
        (exposure_summary['Capture_Pending_Count'] > 0) | 
        (exposure_summary['ERP_Payable_Outstanding'] > 0) |
        (exposure_summary['Edviron_Risk_Amount'] > 0)
    ]
    
    exposure_summary.to_csv('Report_Exposure_Analysis.csv')
    print(exposure_summary)
    print("\n✓ Saved to Report_Exposure_Analysis.csv")
    
    # Report 6: User Frequency Analysis
    print("\n👥 Report 6: User Frequency Analysis")
    print("-"*80)
    
    user_frequency = df.groupby('Student Name').agg({
        'Order ID': 'count',
        'Transaction Amt': 'sum'
    }).rename(columns={
        'Order ID': 'Payment_Frequency',
        'Transaction Amt': 'Total_Spent'
    }).sort_values('Payment_Frequency', ascending=False)
    
    user_frequency.to_csv('Report_User_Frequency.csv')
    print(user_frequency.head(20))
    print(f"\n✓ Saved to Report_User_Frequency.csv")
    print(f"   Total unique users: {len(user_frequency)}")
    print(f"   Users with multiple payments: {(user_frequency['Payment_Frequency'] > 1).sum()}")
    
    # Summary of all reports
    print("\n" + "="*80)
    print("✓ ALL REPORTS GENERATED SUCCESSFULLY")
    print("="*80)
    print("\nGenerated report files:")
    print("  1. Report_Time_Summary.csv")
    print("  2. Report_Partner_Performance.csv")
    print("  3. Report_Gateway_Analysis.csv")
    print("  4. Report_Payment_Method_Analysis.csv")
    print("  5. Report_Exposure_Analysis.csv")
    print("  6. Report_User_Frequency.csv")


if __name__ == "__main__":
    generate_all_reports()
