"""
Master script to run complete Edviron Revenue Analytics pipeline
"""
import subprocess
import sys

def run_script(script_name, description):
    """Run a Python script and handle errors"""
    print("\n" + "="*80)
    print(f"RUNNING: {description}")
    print("="*80)
    
    try:
        result = subprocess.run(
            [sys.executable, script_name],
            capture_output=True,
            text=True,
            check=True
        )
        print(result.stdout)
        if result.stderr:
            print("Warnings:", result.stderr)
        print(f"✓ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Error in {description}:")
        print(e.stdout)
        print(e.stderr)
        return False
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
        return False

def main():
    """Run complete pipeline"""
    print("\n" + "="*80)
    print("EDVIRON REVENUE ANALYTICS - COMPLETE PIPELINE")
    print("="*80)
    print("\nThis will:")
    print("  1. Process and clean the raw data")
    print("  2. Calculate all revenue metrics")
    print("  3. Generate summary reports")
    print("  4. Create Power BI-ready outputs")
    print("\n" + "="*80)
    
    # Step 1: Process data
    success = run_script('data_processor.py', 'Data Processing & Revenue Calculation')
    if not success:
        print("\n✗ Pipeline failed at data processing step")
        return
    
    # Step 2: Generate reports
    success = run_script('generate_reports.py', 'Report Generation')
    if not success:
        print("\n✗ Pipeline failed at report generation step")
        return
    
    # Final summary
    print("\n" + "="*80)
    print("✓ COMPLETE PIPELINE FINISHED SUCCESSFULLY!")
    print("="*80)
    
    print("\n📁 Generated Files:")
    print("   Data Files:")
    print("     • Clean_Data.csv")
    print("     • Calc_Model.csv (← Import this into Power BI)")
    print("     • Revenue_Analytics_Processed.xlsx")
    
    print("\n   Report Files:")
    print("     • Report_Time_Summary.csv")
    print("     • Report_Partner_Performance.csv")
    print("     • Report_Gateway_Analysis.csv")
    print("     • Report_Payment_Method_Analysis.csv")
    print("     • Report_Exposure_Analysis.csv")
    print("     • Report_User_Frequency.csv")
    
    print("\n   Documentation:")
    print("     • POWER_BI_SETUP_GUIDE.md (← Read this to build dashboard)")
    print("     • ASSUMPTIONS_AND_EXPLANATION.md (← Include in submission)")
    
    print("\n" + "="*80)
    print("NEXT STEPS:")
    print("="*80)
    print("1. Open Power BI Desktop")
    print("2. Import 'Calc_Model.csv'")
    print("3. Follow instructions in 'POWER_BI_SETUP_GUIDE.md'")
    print("4. Build the interactive dashboard")
    print("5. Save as 'Revenue_Analytics.pbix'")
    print("6. Take screenshots and record video walkthrough")
    print("7. Submit via Google Form")
    print("\n" + "="*80)

if __name__ == "__main__":
    main()
