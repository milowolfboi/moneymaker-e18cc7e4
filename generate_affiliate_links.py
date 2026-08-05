#!/usr/bin/env python3
import requests

def generate_affiliate_link(product_id, affiliate_id):
    base_url = 'https://example.com/api/products/'
    response = requests.get(f'{base_url}{product_id}')
    if response.status_code == 200:
        product_data = response.json()
        affiliate_url = f'https://example.com/product/{product_id}?affiliate={affiliate_id}'
        return affiliate_url
    else:
        raise Exception('Failed to fetch product data')

if __name__ == '__main__':
    product_id = '12345'
    affiliate_id = '67890'
    try:
        link = generate_affiliate_link(product_id, affiliate_id)
        print(f'Generated Affiliate Link: {link}')
    except Exception as e:
        print(e)