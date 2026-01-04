
from datetime import datetime
from utils.file_handler import (
    read_sales_data, 
    parse_transactions, 
    validate_and_filter,
    display_filter_options
)
from utils.data_processor import (
    calculate_total_revenue,
    region_wise_sales,
    top_selling_products,
    customer_analysis,
    daily_sales_trend,
    find_peak_sales_day,
    low_performing_products
)
from utils.api_handler import (
    fetch_all_products,
    create_product_mapping,
    enrich_sales_data,
    save_enriched_data
)


def generate_sales_report(transactions, enriched_transactions, output_file='output/sales_report.txt'):
    """
    Generates comprehensive sales report
    """
    try:
        with open(output_file, 'w', encoding='utf-8') as file:
            # 1. HEADER
            file.write("=" * 60 + "\n")
            file.write("SALES ANALYTICS REPORT\n")
            file.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            file.write(f"Records Processed: {len(transactions)}\n")
            file.write("=" * 60 + "\n\n")
            
            # 2. OVERALL SUMMARY
            total_revenue = calculate_total_revenue(transactions)
            total_transactions = len(transactions)
            avg_order_value = total_revenue / total_transactions if total_transactions > 0 else 0
            
            dates = [t['Date'] for t in transactions]
            min_date = min(dates) if dates else 'N/A'
            max_date = max(dates) if dates else 'N/A'
            
            file.write("OVERALL SUMMARY\n")
            file.write("-" * 60 + "\n")
            file.write(f"Total Revenue: ₹{total_revenue:,.2f}\n")
            file.write(f"Total Transactions: {total_transactions}\n")
            file.write(f"Average Order Value: ₹{avg_order_value:,.2f}\n")
            file.write(f"Date Range: {min_date} to {max_date}\n\n")
            
            # 3. REGION-WISE PERFORMANCE
            region_data = region_wise_sales(transactions)
            file.write("REGION-WISE PERFORMANCE\n")
            file.write("-" * 60 + "\n")
            file.write(f"{'Region':<15} {'Sales':<20} {'% of Total':<15} {'Transactions':<15}\n")
            file.write("-" * 60 + "\n")
            for region, data in region_data.items():
                file.write(f"{region:<15} ₹{data['total_sales']:>15,.2f} {data['percentage']:>12.2f}% {data['transaction_count']:>15}\n")
            file.write("\n")
            
            # 4. TOP 5 PRODUCTS
            top_products = top_selling_products(transactions, 5)
            file.write("TOP 5 PRODUCTS\n")
            file.write("-" * 60 + "\n")
            file.write(f"{'Rank':<8} {'Product Name':<25} {'Qty Sold':<12} {'Revenue':<20}\n")
            file.write("-" * 60 + "\n")
            for rank, (name, qty, revenue) in enumerate(top_products, 1):
                file.write(f"{rank:<8} {name:<25} {qty:<12} ₹{revenue:>15,.2f}\n")
            file.write("\n")
            
            # 5. TOP 5 CUSTOMERS
            customer_data = customer_analysis(transactions)
            top_customers = list(customer_data.items())[:5]
            file.write("TOP 5 CUSTOMERS\n")
            file.write("-" * 60 + "\n")
            file.write(f"{'Rank':<8} {'Customer ID':<15} {'Total Spent':<20} {'Order Count':<15}\n")
            file.write("-" * 60 + "\n")
            for rank, (cust_id, data) in enumerate(top_customers, 1):
                file.write(f"{rank:<8} {cust_id:<15} ₹{data['total_spent']:>15,.2f} {data['purchase_count']:>15}\n")
            file.write("\n")
            
            # 6. DAILY SALES TREND
            daily_data = daily_sales_trend(transactions)
            file.write("DAILY SALES TREND\n")
            file.write("-" * 60 + "\n")
            file.write(f"{'Date':<15} {'Revenue':<20} {'Transactions':<15} {'Unique Customers':<15}\n")
            file.write("-" * 60 + "\n")
            for date, data in daily_data.items():
                file.write(f"{date:<15} ₹{data['revenue']:>15,.2f} {data['transaction_count']:>15} {data['unique_customers']:>20}\n")
            file.write("\n")
            
            # 7. PRODUCT PERFORMANCE ANALYSIS
            peak_day, peak_revenue, peak_count = find_peak_sales_day(transactions)
            low_products = low_performing_products(transactions, 10)
            
            file.write("PRODUCT PERFORMANCE ANALYSIS\n")
            file.write("-" * 60 + "\n")
            file.write(f"Best Selling Day: {peak_day} (₹{peak_revenue:,.2f}, {peak_count} transactions)\n\n")
            
            if low_products:
                file.write("Low Performing Products (Quantity < 10):\n")
                for name, qty, revenue in low_products:
                    file.write(f"  - {name}: {qty} units, ₹{revenue:,.2f}\n")
            else:
                file.write("No low performing products found.\n")
            
            file.write("\nAverage Transaction Value per Region:\n")
            for region, data in region_data.items():
                avg = data['total_sales'] / data['transaction_count'] if data['transaction_count'] > 0 else 0
                file.write(f"  - {region}: ₹{avg:,.2f}\n")
            file.write("\n")
            
            # 8. API ENRICHMENT SUMMARY
            total_enriched = len(enriched_transactions)
            matched_count = sum(1 for t in enriched_transactions if t.get('API_Match', False))
            success_rate = (matched_count / total_enriched * 100) if total_enriched > 0 else 0
            
            file.write("API ENRICHMENT SUMMARY\n")
            file.write("-" * 60 + "\n")
            file.write(f"Total Products Enriched: {matched_count}/{total_enriched}\n")
            file.write(f"Success Rate: {success_rate:.2f}%\n\n")
            
            unmatched = [t for t in enriched_transactions if not t.get('API_Match', False)]
            if unmatched:
                file.write("Products that could not be enriched:\n")
                unmatched_products = set(t['ProductID'] + ' - ' + t['ProductName'] for t in unmatched)
                for product in sorted(unmatched_products):
                    file.write(f"  - {product}\n")
            else:
                file.write("All products successfully enriched!\n")
            
            file.write("\n" + "=" * 60 + "\n")
            file.write("END OF REPORT\n")
            file.write("=" * 60 + "\n")
        
        print(f"✓ Report saved to: {output_file}")
        
    except Exception as e:
        print(f"✗ Error generating report: {e}")


def main():
    """
    Main execution function
    """
    try:
        print("=" * 50)
        print("SALES ANALYTICS SYSTEM")
        print("=" * 50)
        
        # Step 1: Read sales data
        print("\n[1/10] Reading sales data...")
        raw_lines = read_sales_data('data/sales_data.txt')
        print(f"✓ Successfully read {len(raw_lines)} transactions")
        
        # Step 2: Parse and clean data
        print("\n[2/10] Parsing and cleaning data...")
        all_transactions = parse_transactions(raw_lines)
        print(f"✓ Parsed {len(all_transactions)} records")
        
        # Display filter options
        regions, min_amt, max_amt = display_filter_options(all_transactions)
        
        # Ask user for filtering
        filter_choice = input("Do you want to filter data? (y/n): ").strip().lower()
        
        selected_region = None
        selected_min_amount = None
        selected_max_amount = None
        
        if filter_choice == 'y':
            # Region filter
            region_choice = input(f"\nEnter region ({', '.join(regions)}) or press Enter to skip: ").strip()
            if region_choice and region_choice in regions:
                selected_region = region_choice
            
            # Amount filter
            amount_choice = input("\nFilter by amount? (y/n): ").strip().lower()
            if amount_choice == 'y':
                try:
                    min_input = input(f"Enter minimum amount (or press Enter for {min_amt}): ").strip()
                    if min_input:
                        selected_min_amount = float(min_input)
                    
                    max_input = input(f"Enter maximum amount (or press Enter for {max_amt}): ").strip()
                    if max_input:
                        selected_max_amount = float(max_input)
                except ValueError:
                    print("Invalid amount entered. Skipping amount filter.")
        
        # Step 4: Validate and filter transactions
        print("\n[4/10] Validating transactions...")
        valid_transactions, invalid_count, summary = validate_and_filter(
            all_transactions, 
            selected_region, 
            selected_min_amount, 
            selected_max_amount
        )
        
        print(f"\nTotal records parsed: {summary['total_input']}")
        print(f"Invalid records removed: {summary['invalid']}")
        print(f"Valid records after cleaning: {summary['total_input'] - summary['invalid']}")
        if summary['filtered_by_region'] > 0:
            print(f"Records filtered by region: {summary['filtered_by_region']}")
        if summary['filtered_by_amount'] > 0:
            print(f"Records filtered by amount: {summary['filtered_by_amount']}")
        print(f"Final record count: {summary['final_count']}")
        
        # Step 5: Analyze sales data
        print("\n[5/10] Analyzing sales data...")
        total_revenue = calculate_total_revenue(valid_transactions)
        print(f"✓ Analysis complete (Total Revenue: ₹{total_revenue:,.2f})")
        
        # Step 6: Fetch product data from API
        print("\n[6/10] Fetching product data from API...")
        api_products = fetch_all_products()
        product_mapping = create_product_mapping(api_products)
        
        # Step 7: Enrich sales data
        print("\n[7/10] Enriching sales data...")
        enriched_transactions = enrich_sales_data(valid_transactions, product_mapping)
        
        # Step 8: Save enriched data
        print("\n[8/10] Saving enriched data...")
        save_enriched_data(enriched_transactions)
        
        # Step 9: Generate report
        print("\n[9/10] Generating report...")
        generate_sales_report(valid_transactions, enriched_transactions)
        
        # Step 10: Complete
        print("\n[10/10] Process Complete!")
        print("=" * 50)
        print("\nOutput files created:")
        print("  - data/enriched_sales_data.txt")
        print("  - output/sales_report.txt")
        print("=" * 50)
        
    except FileNotFoundError as e:
        print(f"\n✗ Error: {e}")
        print("Please make sure the data/sales_data.txt file exists.")
    except Exception as e:
        print(f"\n✗ Unexpected error occurred: {e}")
        print("Please check your data and try again.")


if __name__ == "__main__":
    main()