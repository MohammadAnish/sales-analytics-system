

def calculate_total_revenue(transactions):
    """
    Calculates total revenue from all transactions
    Returns: float (total revenue)
    Expected Output: Single number representing sum of (Quantity * UnitPrice)
    Example: 1545000.50
    """
    total = sum(t['Quantity'] * t['UnitPrice'] for t in transactions)
    return total


def region_wise_sales(transactions):
    """
    Calculates region-wise sales analysis
    
    Expected Output Format:
    {
        'North': {
            'total_sales': 450000.0,
            'transaction_count': 15,
            'percentage': 29.13
        },
        'South': {...},
        ...
    }
    """
    region_data = {}
    total_revenue = calculate_total_revenue(transactions)
    
    for transaction in transactions:
        region = transaction['Region']
        amount = transaction['Quantity'] * transaction['UnitPrice']
        
        if region not in region_data:
            region_data[region] = {
                'total_sales': 0.0,
                'transaction_count': 0,
                'percentage': 0.0
            }
        
        region_data[region]['total_sales'] += amount
        region_data[region]['transaction_count'] += 1
    
    # Calculate percentages
    for region in region_data:
        if total_revenue > 0:
            region_data[region]['percentage'] = round(
                (region_data[region]['total_sales'] / total_revenue) * 100, 2
            )
    
    # Sort by total_sales descending
    sorted_regions = dict(sorted(
        region_data.items(),
        key=lambda x: x[1]['total_sales'],
        reverse=True
    ))
    
    return sorted_regions


def top_selling_products(transactions, n=5):
    """
    Returns top selling products
    
    Expected Output Format:
    [
        ('Laptop', 45, 2250000.0),   # (ProductName, TotalQuantity, TotalRevenue)
        ('Mouse', 38, 19000.0),
        ...
    ]
    """
    product_data = {}
    
    for transaction in transactions:
        product_name = transaction['ProductName']
        quantity = transaction['Quantity']
        revenue = transaction['Quantity'] * transaction['UnitPrice']
        
        if product_name not in product_data:
            product_data[product_name] = {
                'total_quantity': 0,
                'total_revenue': 0.0
            }
        
        product_data[product_name]['total_quantity'] += quantity
        product_data[product_name]['total_revenue'] += revenue
    
    # Convert to list of tuples and sort by quantity descending
    product_list = [
        (name, data['total_quantity'], data['total_revenue'])
        for name, data in product_data.items()
    ]
    
    product_list.sort(key=lambda x: x[1], reverse=True)
    
    return product_list[:n]


def customer_analysis(transactions):
    """
    Analyzes customer purchase behavior
    
    Expected Output Format:
    {
        'C001': {
            'total_spent': 95000.0,
            'purchase_count': 3,
            'avg_order_value': 31666.67,
            'products_bought': ['Laptop', 'Mouse', 'Keyboard']
        },
        'C002': {...},
        ...
    }
    """
    customer_data = {}
    
    for transaction in transactions:
        customer_id = transaction['CustomerID']
        amount = transaction['Quantity'] * transaction['UnitPrice']
        product_name = transaction['ProductName']
        
        if customer_id not in customer_data:
            customer_data[customer_id] = {
                'total_spent': 0.0,
                'purchase_count': 0,
                'avg_order_value': 0.0,
                'products_bought': []
            }
        
        customer_data[customer_id]['total_spent'] += amount
        customer_data[customer_id]['purchase_count'] += 1
        
        # Add unique products
        if product_name not in customer_data[customer_id]['products_bought']:
            customer_data[customer_id]['products_bought'].append(product_name)
    
    # Calculate average order value
    for customer_id in customer_data:
        total = customer_data[customer_id]['total_spent']
        count = customer_data[customer_id]['purchase_count']
        customer_data[customer_id]['avg_order_value'] = round(total / count, 2) if count > 0 else 0.0
    
    # Sort by total_spent descending
    sorted_customers = dict(sorted(
        customer_data.items(),
        key=lambda x: x[1]['total_spent'],
        reverse=True
    ))
    
    return sorted_customers


def daily_sales_trend(transactions):
    """
    Analyzes daily sales trends
    
    Expected Output Format:
    {
        '2024-12-01': {
            'revenue': 125000.0,
            'transaction_count': 8,
            'unique_customers': 6
        },
        '2024-12-02': {...},
        ...
    }
    """
    daily_data = {}
    
    for transaction in transactions:
        date = transaction['Date']
        amount = transaction['Quantity'] * transaction['UnitPrice']
        customer_id = transaction['CustomerID']
        
        if date not in daily_data:
            daily_data[date] = {
                'revenue': 0.0,
                'transaction_count': 0,
                'unique_customers': set()
            }
        
        daily_data[date]['revenue'] += amount
        daily_data[date]['transaction_count'] += 1
        daily_data[date]['unique_customers'].add(customer_id)
    
    # Convert set to count
    for date in daily_data:
        daily_data[date]['unique_customers'] = len(daily_data[date]['unique_customers'])
    
    # Sort by date chronologically
    sorted_daily = dict(sorted(daily_data.items()))
    
    return sorted_daily


def find_peak_sales_day(transactions):
    """
    Finds the day with highest sales
    
    Expected Output Format:
    ('2024-12-15', 185000.0, 12)
    (Returns: date, revenue, transaction count)
    """
    daily_data = daily_sales_trend(transactions)
    
    if not daily_data:
        return None, 0.0, 0
    
    peak_day = max(daily_data.items(), key=lambda x: x[1]['revenue'])
    
    return (
        peak_day[0],
        peak_day[1]['revenue'],
        peak_day[1]['transaction_count']
    )


def low_performing_products(transactions, threshold=10):
    """
    Identifies low performing products
    
    Expected Output Format:
    [
        ('Webcam', 4, 12000.0),     # (ProductName, TotalQuantity, TotalRevenue)
        ('Headphones', 7, 10500.0),
        ...
    ]
    """
    product_data = {}
    
    for transaction in transactions:
        product_name = transaction['ProductName']
        quantity = transaction['Quantity']
        revenue = transaction['Quantity'] * transaction['UnitPrice']
        
        if product_name not in product_data:
            product_data[product_name] = {
                'total_quantity': 0,
                'total_revenue': 0.0
            }
        
        product_data[product_name]['total_quantity'] += quantity
        product_data[product_name]['total_revenue'] += revenue
    
    # Filter products below threshold
    low_products = [
        (name, data['total_quantity'], data['total_revenue'])
        for name, data in product_data.items()
        if data['total_quantity'] < threshold
    ]
    
    # Sort by quantity ascending
    low_products.sort(key=lambda x: x[1])
    
    return low_products