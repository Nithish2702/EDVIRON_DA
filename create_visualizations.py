"""
Create sample visualizations for reference
(These are static images - Power BI will have interactive versions)
"""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

def create_visualizations():
    """Generate sample visualizations"""
    
    print("="*80)
    print("CREATING SAMPLE VISUALIZATIONS")
    print("="*80)
    
    try:
        # Load data
        df = pd.read_csv('Calc_Model.csv')
        df['Date_Parsed'] = pd.to_datetime(df['Date_Parsed'])
        
        # Create figure directory
        import os
        if not os.path.exists('visualizations'):
            os.makedirs('visualizations')
        
        # 1. Revenue Split Pie Chart
        print("\n📊 Creating Revenue Split chart...")
        fig, ax = plt.subplots(figsize=(10, 8))
        revenue_data = [
            df['ERP_Revenue'].sum(),
            df['Edviron_Net_Revenue'].sum()
        ]
        labels = ['ERP Revenue', 'Edviron Net Revenue']
        colors = ['#FF6B6B', '#4ECDC4']
        
        ax.pie(revenue_data, labels=labels, autopct='%1.1f%%', 
               colors=colors, startangle=90, textprops={'fontsize': 14})
        ax.set_title('Revenue Split: ERP vs Edviron', fontsize=16, fontweight='bold', pad=20)
        plt.tight_layout()
        plt.savefig('visualizations/1_revenue_split.png', dpi=300, bbox_inches='tight')
        plt.close()
        print("✓ Saved: visualizations/1_revenue_split.png")
        
        # 2. Time Trend Line Chart
        print("\n📈 Creating Time Trend chart...")
        fig, ax = plt.subplots(figsize=(14, 6))
        
        time_data = df.groupby('Month').agg({
            'Transaction Amt': 'sum',
            'ERP_Revenue': 'sum',
            'Edviron_Net_Revenue': 'sum'
        }).reset_index()
        
        ax.plot(time_data['Month'], time_data['Transaction Amt'], 
                marker='o', linewidth=2, label='GMV', color='#3498db')
        ax.plot(time_data['Month'], time_data['ERP_Revenue'], 
                marker='s', linewidth=2, label='ERP Revenue', color='#e74c3c')
        ax.plot(time_data['Month'], time_data['Edviron_Net_Revenue'], 
                marker='^', linewidth=2, label='Edviron Net Revenue', color='#2ecc71')
        
        ax.set_title('Revenue Trend Over Time', fontsize=16, fontweight='bold', pad=20)
        ax.set_xlabel('Month', fontsize=12)
        ax.set_ylabel('Amount (₹)', fontsize=12)
        ax.legend(fontsize=11)
        ax.grid(True, alpha=0.3)
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig('visualizations/2_time_trend.png', dpi=300, bbox_inches='tight')
        plt.close()
        print("✓ Saved: visualizations/2_time_trend.png")
        
        # 3. Gateway Contribution Bar Chart
        print("\n🏦 Creating Gateway Contribution chart...")
        fig, ax = plt.subplots(figsize=(10, 6))
        
        gateway_data = df.groupby('Gateway')['Transaction Amt'].sum().sort_values(ascending=True)
        
        gateway_data.plot(kind='barh', ax=ax, color='#9b59b6')
        ax.set_title('GMV by Gateway', fontsize=16, fontweight='bold', pad=20)
        ax.set_xlabel('Total GMV (₹)', fontsize=12)
        ax.set_ylabel('Gateway', fontsize=12)
        
        # Add value labels
        for i, v in enumerate(gateway_data.values):
            ax.text(v, i, f' ₹{v:,.0f}', va='center', fontsize=10)
        
        plt.tight_layout()
        plt.savefig('visualizations/3_gateway_contribution.png', dpi=300, bbox_inches='tight')
        plt.close()
        print("✓ Saved: visualizations/3_gateway_contribution.png")
        
        # 4. Payment Method Distribution
        print("\n💳 Creating Payment Method Distribution chart...")
        fig, ax = plt.subplots(figsize=(10, 8))
        
        method_data = df['Payment Method'].value_counts()
        colors_method = ['#f39c12', '#16a085', '#8e44ad', '#c0392b']
        
        ax.pie(method_data.values, labels=method_data.index, autopct='%1.1f%%',
               colors=colors_method, startangle=90, textprops={'fontsize': 12})
        ax.set_title('Transaction Volume by Payment Method', fontsize=16, fontweight='bold', pad=20)
        plt.tight_layout()
        plt.savefig('visualizations/4_payment_method_mix.png', dpi=300, bbox_inches='tight')
        plt.close()
        print("✓ Saved: visualizations/4_payment_method_mix.png")
        
        # 5. Partner Performance Bar Chart
        print("\n🏢 Creating Partner Performance chart...")
        fig, ax = plt.subplots(figsize=(12, 8))
        
        partner_data = df.groupby('Institute Name').agg({
            'Transaction Amt': 'sum',
            'ERP_Revenue': 'sum',
            'Edviron_Net_Revenue': 'sum'
        }).sort_values('Transaction Amt', ascending=False).head(10)
        
        x = range(len(partner_data))
        width = 0.25
        
        ax.bar([i - width for i in x], partner_data['Transaction Amt'], 
               width, label='GMV', color='#3498db')
        ax.bar(x, partner_data['ERP_Revenue'], 
               width, label='ERP Revenue', color='#e74c3c')
        ax.bar([i + width for i in x], partner_data['Edviron_Net_Revenue'], 
               width, label='Edviron Net Revenue', color='#2ecc71')
        
        ax.set_title('Top 10 Partners by GMV', fontsize=16, fontweight='bold', pad=20)
        ax.set_xlabel('Partner', fontsize=12)
        ax.set_ylabel('Amount (₹)', fontsize=12)
        ax.set_xticks(x)
        ax.set_xticklabels(partner_data.index, rotation=45, ha='right')
        ax.legend(fontsize=11)
        ax.grid(True, alpha=0.3, axis='y')
        plt.tight_layout()
        plt.savefig('visualizations/5_partner_performance.png', dpi=300, bbox_inches='tight')
        plt.close()
        print("✓ Saved: visualizations/5_partner_performance.png")
        
        # 6. Success Rate by Gateway
        print("\n✅ Creating Success Rate chart...")
        fig, ax = plt.subplots(figsize=(10, 6))
        
        gateway_success = df.groupby('Gateway').agg({
            'Is_Success': 'sum',
            'Order ID': 'count'
        })
        gateway_success['Success_Rate'] = (gateway_success['Is_Success'] / gateway_success['Order ID'] * 100)
        gateway_success = gateway_success.sort_values('Success_Rate', ascending=True)
        
        gateway_success['Success_Rate'].plot(kind='barh', ax=ax, color='#27ae60')
        ax.set_title('Success Rate by Gateway', fontsize=16, fontweight='bold', pad=20)
        ax.set_xlabel('Success Rate (%)', fontsize=12)
        ax.set_ylabel('Gateway', fontsize=12)
        ax.set_xlim(0, 100)
        
        # Add value labels
        for i, v in enumerate(gateway_success['Success_Rate'].values):
            ax.text(v, i, f' {v:.1f}%', va='center', fontsize=10)
        
        plt.tight_layout()
        plt.savefig('visualizations/6_success_rate_by_gateway.png', dpi=300, bbox_inches='tight')
        plt.close()
        print("✓ Saved: visualizations/6_success_rate_by_gateway.png")
        
        # Create summary dashboard mockup
        print("\n📊 Creating Dashboard Mockup...")
        fig = plt.figure(figsize=(16, 10))
        fig.suptitle('Edviron Revenue Analytics Dashboard', fontsize=20, fontweight='bold', y=0.98)
        
        # KPI boxes
        kpis = [
            ('Total Transactions', f"{len(df):,}"),
            ('Total GMV', f"₹{df['Transaction Amt'].sum():,.0f}"),
            ('ERP Revenue', f"₹{df['ERP_Revenue'].sum():,.0f}"),
            ('Edviron Net Revenue', f"₹{df['Edviron_Net_Revenue'].sum():,.0f}"),
            ('Edviron Gross Revenue', f"₹{df['Edviron_Gross_Revenue'].sum():,.0f}"),
            ('Pending Exposure', f"₹{df['Edviron_Risk_Amount'].sum():,.0f}"),
            ('Unique Users', f"{df['Student Name'].nunique():,}"),
            ('Avg Frequency', f"{len(df) / df['Student Name'].nunique():.2f}")
        ]
        
        for i, (label, value) in enumerate(kpis):
            ax = plt.subplot(4, 4, i+1)
            ax.text(0.5, 0.6, value, ha='center', va='center', fontsize=16, fontweight='bold')
            ax.text(0.5, 0.3, label, ha='center', va='center', fontsize=10)
            ax.set_xlim(0, 1)
            ax.set_ylim(0, 1)
            ax.axis('off')
            ax.add_patch(plt.Rectangle((0.05, 0.1), 0.9, 0.8, fill=False, edgecolor='gray', linewidth=2))
        
        plt.tight_layout()
        plt.savefig('visualizations/7_dashboard_mockup.png', dpi=300, bbox_inches='tight')
        plt.close()
        print("✓ Saved: visualizations/7_dashboard_mockup.png")
        
        print("\n" + "="*80)
        print("✓ ALL VISUALIZATIONS CREATED SUCCESSFULLY!")
        print("="*80)
        print("\nGenerated visualizations in 'visualizations/' folder:")
        print("  1. Revenue Split")
        print("  2. Time Trend")
        print("  3. Gateway Contribution")
        print("  4. Payment Method Mix")
        print("  5. Partner Performance")
        print("  6. Success Rate by Gateway")
        print("  7. Dashboard Mockup")
        print("\nNote: These are static images for reference.")
        print("Your Power BI dashboard will be interactive!")
        
    except FileNotFoundError:
        print("\n✗ Error: Calc_Model.csv not found!")
        print("Please run 'python run_all.py' first to generate the data.")
    except Exception as e:
        print(f"\n✗ Error creating visualizations: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    create_visualizations()
