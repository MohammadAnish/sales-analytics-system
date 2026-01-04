

def read_sales_data(filename):
    """
    Reads sales data from file handling encoding issues
    Returns: list of raw lines (strings)
    
    Expected Output Format:
    ['T001|2024-12-01|P101|Laptop|2|45000|C001|North', ...]
    """
    encodings = ['utf-8', 'latin-1', 'cp1252']
    
    for encoding in encodings:
        try:
            with open(filename, 'r', encoding=encoding) as file:
                lines = file.readlines()
                # Skip header and remove empty lines
                raw_lines = [line.strip() for line in lines[1:] if line.strip()]
                return raw_lines
        except UnicodeDecodeError:
            continue
        except FileNotFoundError:
            raise FileNotFoundError(f"Error: File '{filename}' not found. Please check the file path.")
    
    raise ValueError(f"Could not read file with any of the supported encodings: {encodings}")


def parse_transactions(raw_lines):
    """
    Parses raw lines into clean list of dictionaries
    
    Returns: list of dictionaries with keys:
    ['TransactionID', 'Date', 'ProductID', 'ProductName',
     'Quantity', 'UnitPrice', 'CustomerID', 'Region']
    
    Expected Output Format:
    [
        {
            'TransactionID': 'T001',
            'Date': '2024-12-01',
            'ProductID': 'P101',
            'ProductName': 'Laptop',
            'Quantity': 2,          # int type
            'UnitPrice': 45000.0,   # float type
            'CustomerID': 'C001',
            'Region': 'North'
        },
        ...
    ]
    """
    transactions = []
    
    for line in raw_lines:
        fields = line.split('|')
        
        # Skip rows with incorrect number of fields
        if len(fields) != 8:
            continue
        
        try:
            # Extract fields
            transaction_id = fields[0].strip()
            date = fields[1].strip()
            product_id = fields[2].strip()
            product_name = fields[3].strip()
            quantity_str = fields[4].strip()
            unit_price_str = fields[5].strip()
            customer_id = fields[6].strip()
            region = fields[7].strip()
            
            # Handle commas in ProductName (remove them)
            product_name = product_name.replace(',', ' ')
            
            # Remove commas from numeric fields and convert to proper types
            quantity_str = quantity_str.replace(',', '')
            unit_price_str = unit_price_str.replace(',', '')
            
            quantity = int(quantity_str)
            unit_price = float(unit_price_str)
            
            # Create transaction dictionary
            transaction = {
                'TransactionID': transaction_id,
                'Date': date,
                'ProductID': product_id,
                'ProductName': product_name,
                'Quantity': quantity,
                'UnitPrice': unit_price,
                'CustomerID': customer_id,
                'Region': region
            }
            
            transactions.append(transaction)
            
        except (ValueError, IndexError):
            # Skip rows with conversion errors
            continue
    
    return transactions


def validate_and_filter(transactions, region=None, min_amount=None, max_amount=None):
    """
    Validates transactions and applies optional filters.
    
    Parameters:
        transactions: list of transaction dictionaries
        region: filter by specific region (optional)
        min_amount: minimum transaction amount (Quantity * UnitPrice) (optional)
        max_amount: maximum transaction amount (optional)
    
    Returns:
        tuple: (
            [list of valid filtered transactions],
            invalid_count,
            {
                'total_input': 100,
                'invalid': 5,
                'filtered_by_region': 20,
                'filtered_by_amount': 10,
                'final_count': 65
            }
        )
    """
    total_input = len(transactions)
    valid_transactions = []
    invalid_count = 0
    
    # Validation rules
    for transaction in transactions:
        is_valid = True
        
        # Check Quantity > 0
        if transaction['Quantity'] <= 0:
            is_valid = False
        
        # Check UnitPrice > 0
        if transaction['UnitPrice'] <= 0:
            is_valid = False
        
        # Check all required fields are present
        if not all([
            transaction.get('TransactionID'),
            transaction.get('Date'),
            transaction.get('ProductID'),
            transaction.get('ProductName'),
            transaction.get('CustomerID'),
            transaction.get('Region')
        ]):
            is_valid = False
        
        # Check TransactionID starts with 'T'
        if not transaction['TransactionID'].startswith('T'):
            is_valid = False
        
        # Check ProductID starts with 'P'
        if not transaction['ProductID'].startswith('P'):
            is_valid = False
        
        # Check CustomerID starts with 'C'
        if not transaction['CustomerID'].startswith('C'):
            is_valid = False
        
        if is_valid:
            valid_transactions.append(transaction)
        else:
            invalid_count += 1
    
    # Apply filters
    filtered_transactions = valid_transactions.copy()
    filtered_by_region = 0
    filtered_by_amount = 0
    
    # Filter by region
    if region:
        before_filter = len(filtered_transactions)
        filtered_transactions = [t for t in filtered_transactions if t['Region'] == region]
        filtered_by_region = before_filter - len(filtered_transactions)
    
    # Filter by amount
    if min_amount is not None or max_amount is not None:
        before_filter = len(filtered_transactions)
        temp = []
        for t in filtered_transactions:
            amount = t['Quantity'] * t['UnitPrice']
            if min_amount is not None and amount < min_amount:
                continue
            if max_amount is not None and amount > max_amount:
                continue
            temp.append(t)
        filtered_transactions = temp
        filtered_by_amount = before_filter - len(filtered_transactions)
    
    summary = {
        'total_input': total_input,
        'invalid': invalid_count,
        'filtered_by_region': filtered_by_region,
        'filtered_by_amount': filtered_by_amount,
        'final_count': len(filtered_transactions)
    }
    
    return filtered_transactions, invalid_count, summary


def display_filter_options(transactions):
    """
    Displays available regions and amount range to user
    """
    # Get unique regions
    regions = sorted(set(t['Region'] for t in transactions))
    
    # Calculate amount range
    amounts = [t['Quantity'] * t['UnitPrice'] for t in transactions]
    min_amt = min(amounts) if amounts else 0
    max_amt = max(amounts) if amounts else 0
    
    print("\n[3/10] Filter Options Available:")
    print(f"Regions: {', '.join(regions)}")
    print(f"Amount Range: ₹{min_amt:,.0f} - ₹{max_amt:,.0f}")
    
    return regions, min_amt, max_amt