# Sales Analytics System

A Python-based sales data analytics system that processes sales transactions, integrates with external APIs, performs comprehensive analysis, and generates detailed reports.

## Project Overview

This system reads sales data from text files, cleans and validates the data, enriches it with product information from an external API (DummyJSON), and generates comprehensive sales reports with insights on revenue, regional performance, customer behavior, and product trends.

## Repository Structure

```
sales-analytics-system/
├── README.md
├── main.py
├── requirements.txt
├── utils/
│   ├── file_handler.py
│   ├── data_processor.py
│   └── api_handler.py
├── data/
│   └── sales_data.txt
└── output/
```

##  How to Run

### Prerequisites

- Python 3.7 or higher
- Internet connection (for API calls)

### Step 1: Clone the Repository

```bash
git clone https://github.com/yourusername/sales-analytics-system.git
cd sales-analytics-system
```

### Step 2: Create Required Directories

Make sure you have the following directory structure:

```bash
mkdir -p data output utils
```

### Step 3: Place the Data File

Ensure `sales_data.txt` is in the `data/` directory:

```
data/sales_data.txt
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- `requests` (for API calls)

### Step 5: Run the Application

```bash
python main.py
```

### Step 6: Follow Interactive Prompts

The system will ask if you want to filter the data:

1. **Filter by Region**: Choose from available regions (North, South, East, West) or skip
2. **Filter by Amount**: Set minimum/maximum transaction amounts or skip

Example interaction:
```
Do you want to filter data? (y/n): y

Enter region (North, South, East, West) or press Enter to skip: North

Filter by amount? (y/n): y
Enter minimum amount (or press Enter for 149): 1000
Enter maximum amount (or press Enter for 818960): 50000
```

### Step 7: View Results

After successful execution, check the output files:

1. **Enriched Data**: `data/enriched_sales_data.txt`
   - Contains original sales data + API enrichment (category, brand, rating)

2. **Sales Report**: `output/sales_report.txt`
   - Comprehensive analytics report with 8 sections

## Features

### 1. Data Processing
- Handles non-UTF-8 encoded files
- Cleans messy data (commas in fields, invalid formats)
- Validates transactions (removes invalid records)
- Filters data by region and transaction amount

### 2. Data Analysis
- **Revenue Analysis**: Total revenue, average order value
- **Regional Performance**: Sales by region with percentages
- **Product Analysis**: Top-selling products, low-performing products
- **Customer Insights**: Top customers, purchase patterns
- **Time-Series Analysis**: Daily sales trends, peak sales days

### 3. API Integration
- Fetches product data from DummyJSON API
- Enriches transactions with product categories, brands, and ratings
- Handles API errors gracefully

### 4. Report Generation
- Generates comprehensive text report with:
  - Overall summary statistics
  - Region-wise performance tables
  - Top 5 products and customers
  - Daily sales trends
  - Product performance analysis
  - API enrichment summary

## Module Descriptions

### `main.py`
Main execution script that orchestrates the entire workflow with interactive filtering options.

### `utils/file_handler.py`
- `read_sales_data()`: Reads file with encoding handling
- `parse_transactions()`: Parses and cleans raw data
- `validate_and_filter()`: Validates transactions and applies filters
- `display_filter_options()`: Shows available filter options to user

### `utils/data_processor.py`
- `calculate_total_revenue()`: Calculates total revenue
- `region_wise_sales()`: Analyzes sales by region
- `top_selling_products()`: Identifies top products
- `customer_analysis()`: Analyzes customer behavior
- `daily_sales_trend()`: Tracks daily sales patterns
- `find_peak_sales_day()`: Finds best performing day
- `low_performing_products()`: Identifies underperforming products

### `utils/api_handler.py`
- `fetch_all_products()`: Fetches products from DummyJSON API
- `create_product_mapping()`: Creates ID-based product mapping
- `enrich_sales_data()`: Enriches transactions with API data
- `save_enriched_data()`: Saves enriched data to file

##  Data Validation Rules

The system removes transactions that have:
- Missing CustomerID or Region
- Quantity ≤ 0
- UnitPrice ≤ 0
- TransactionID not starting with 'T'
- ProductID not starting with 'P'
- CustomerID not starting with 'C'

Valid transactions are cleaned:
- Commas removed from product names
- Commas removed from numeric values
- Proper type conversion (int for Quantity, float for UnitPrice)

## Sample Output

### Console Output
```
========================================
SALES ANALYTICS SYSTEM
========================================
[1/10] Reading sales data...
✓ Successfully read 78 transactions

[2/10] Parsing and cleaning data...
✓ Parsed 78 records

[3/10] Filter Options Available:
Regions: East, North, South, West
Amount Range: ₹149 - ₹818,960
Do you want to filter data? (y/n): n

[4/10] Validating transactions...

Total records parsed: 78
Invalid records removed: 8
Valid records after cleaning: 70
Final record count: 70

[5/10] Analyzing sales data...
✓ Analysis complete (Total Revenue: ₹2,134,567.00)

[6/10] Fetching product data from API...
✓ Successfully fetched 30 products from API

[7/10] Enriching sales data...
✓ Enriched 70/70 transactions (100.0%)

[8/10] Saving enriched data...
✓ Saved to: data/enriched_sales_data.txt

[9/10] Generating report...
✓ Report saved to: output/sales_report.txt

[10/10] Process Complete!
========================================
```

## Troubleshooting

### FileNotFoundError
- Make sure `data/sales_data.txt` exists
- Check that you're running the script from the project root directory

### API Connection Error
- Check your internet connection
- The DummyJSON API might be temporarily down (system will continue with empty API data)

### Module Import Error
- Ensure all files are in the correct directory structure
- Make sure `utils/` directory contains `__init__.py` (can be empty)

### Invalid Data Format
- Verify that `sales_data.txt` uses pipe (|) delimiters
- Ensure the header row matches the expected format





[Mohammad Anish]


