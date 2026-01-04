

import requests
import re


def fetch_all_products():
    """
    Fetches all products from DummyJSON API
    Returns: list of product dictionaries
    Expected Output Format:
    [
        {
            'id': 1,
            'title': 'iPhone 9',
            'category': 'smartphones',
            'brand': 'Apple',
            'price': 549,
            'rating': 4.69
        },
        ...
    ]
    """
    try:
        response = requests.get('https://dummyjson.com/products?limit=100')
        response.raise_for_status()
        data = response.json()
        
        products = []
        for product in data.get('products', []):
            products.append({
                'id': product.get('id'),
                'title': product.get('title'),
                'category': product.get('category'),
                'brand': product.get('brand'),
                'price': product.get('price'),
                'rating': product.get('rating')
            })
        
        print(f"✓ Successfully fetched {len(products)} products from API")
        return products
        
    except requests.exceptions.RequestException as e:
        print(f"✗ API Error: Failed to fetch products - {e}")
        return []
    except Exception as e:
        print(f"✗ Error: {e}")
        return []


def create_product_mapping(api_products):
    """
    Creates a dictionary mapping product IDs to product information
    
    Expected Output Format:
    {
        1: {'title': 'iPhone 9', 'category': 'smartphones', 'brand': 'Apple', 'rating': 4.69},
        2: {'title': 'iPhone X', 'category': 'smartphones', 'brand': 'Apple', 'rating': 4.75},
        ...
    }
    """
    product_mapping = {}
    
    for product in api_products:
        product_id = product['id']
        product_mapping[product_id] = {
            'title': product['title'],
            'category': product['category'],
            'brand': product['brand'],
            'rating': product['rating']
        }
    
    return product_mapping


def enrich_sales_data(transactions, product_mapping):
    """
    Enriches transaction data with API product information
    
    Parameters:
        transactions: list of transaction dictionaries
        product_mapping: dictionary from create_product_mapping()
    
    Expected Output Format (each transaction):
    {
        'TransactionID': 'T001',
        'Date': '2024-12-01',
        'ProductID': 'P101',
        'ProductName': 'Laptop',
        'Quantity': 2,
        'UnitPrice': 45000.0,
        'CustomerID': 'C001',
        'Region': 'North',
        
        # NEW FIELDS ADDED FROM API:
        'API_Category': 'laptops',
        'API_Brand': 'Apple',
        'API_Rating': 4.7,
        'API_Match': True
    }
    """
    enriched_transactions = []
    
    for transaction in transactions:
        enriched = transaction.copy()
        
        try:
            # Extract numeric ID from ProductID (e.g., P101 -> 101)
            product_id_str = transaction['ProductID']
            match = re.search(r'\d+', product_id_str)
            
            if match:
                numeric_id = int(match.group())
                
                # Check if ID exists in product_mapping
                if numeric_id in product_mapping:
                    product_info = product_mapping[numeric_id]
                    enriched['API_Category'] = product_info['category']
                    enriched['API_Brand'] = product_info['brand']
                    enriched['API_Rating'] = product_info['rating']
                    enriched['API_Match'] = True
                else:
                    enriched['API_Category'] = None
                    enriched['API_Brand'] = None
                    enriched['API_Rating'] = None
                    enriched['API_Match'] = False
            else:
                enriched['API_Category'] = None
                enriched['API_Brand'] = None
                enriched['API_Rating'] = None
                enriched['API_Match'] = False
                
        except Exception as e:
            # Handle any errors gracefully
            enriched['API_Category'] = None
            enriched['API_Brand'] = None
            enriched['API_Rating'] = None
            enriched['API_Match'] = False
        
        enriched_transactions.append(enriched)
    
    # Count successful matches
    match_count = sum(1 for t in enriched_transactions if t['API_Match'])
    total_count = len(enriched_transactions)
    success_rate = (match_count / total_count * 100) if total_count > 0 else 0
    
    print(f"✓ Enriched {match_count}/{total_count} transactions ({success_rate:.1f}%)")
    
    return enriched_transactions


def save_enriched_data(enriched_transactions, filename='data/enriched_sales_data.txt'):
    """
    Saves enriched data to file
    
    Expected File Format:
    TransactionID|Date|ProductID|ProductName|Quantity|UnitPrice|CustomerID|Region|API_Category|API_Brand|API_Rating|API_Match
    T001|2024-12-01|P101|Laptop|2|45000.0|C001|North|laptops|Apple|4.7|True
    ...
    """
    try:
        with open(filename, 'w', encoding='utf-8') as file:
            # Write header
            header = 'TransactionID|Date|ProductID|ProductName|Quantity|UnitPrice|CustomerID|Region|API_Category|API_Brand|API_Rating|API_Match\n'
            file.write(header)
            
            # Write data
            for transaction in enriched_transactions:
                line = '|'.join([
                    str(transaction['TransactionID']),
                    str(transaction['Date']),
                    str(transaction['ProductID']),
                    str(transaction['ProductName']),
                    str(transaction['Quantity']),
                    str(transaction['UnitPrice']),
                    str(transaction['CustomerID']),
                    str(transaction['Region']),
                    str(transaction['API_Category']) if transaction['API_Category'] else 'None',
                    str(transaction['API_Brand']) if transaction['API_Brand'] else 'None',
                    str(transaction['API_Rating']) if transaction['API_Rating'] else 'None',
                    str(transaction['API_Match'])
                ])
                file.write(line + '\n')
        
        print(f"✓ Saved to: {filename}")
        
    except Exception as e:
        print(f"✗ Error saving enriched data: {e}")