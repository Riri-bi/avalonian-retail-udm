"""Deterministic synthetic Meridian Retail source exports. No real personal data."""
import argparse
import csv
import json
import random
from datetime import datetime, date, timedelta
from pathlib import Path
from openpyxl import Workbook

BASE = Path(__file__).resolve().parents[1] / 'data' / 'generated'
FIRST = ['Alex', 'Jamie', 'Taylor', 'Jordan', 'Casey', 'Morgan', 'Riley', 'Avery']
LAST = ['Santos', 'Reyes', 'Cruz', 'Garcia', 'Dela Cruz', 'Ramos', 'Lim', 'Tan']


def csv_write(path, rows, fields):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def jsonl_write(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', encoding='utf-8') as f:
        for row in rows:
            f.write(json.dumps(row) + '\n')


def generate(customers=1000, products=100, pos=5000, online=3000,
             inventory_days=30, campaigns=20, seed=42, output=BASE):
    rng = random.Random(seed)
    start = date(2026, 1, 1)
    customer_ids = [f'CUST-{i:06d}' for i in range(1, customers + 1)]
    product_ids = [f'SKU-{i:05d}' for i in range(1, products + 1)]
    crm = []
    for i, cid in enumerate(customer_ids, 1):
        first, last = rng.choice(FIRST), rng.choice(LAST)
        crm.append({'customer_id': cid, 'full_name': f'{first} {last}',
                    'email': f'customer{i:06d}@example.test',
                    'loyalty_tier': rng.choice(['Standard', 'Silver', 'Gold']),
                    'created_at': '2025-01-01T00:00:00'})
    csv_write(output / 'crm/customers.csv', crm, list(crm[0]))

    # Canonical product IDs deliberately use different prefixes by source.
    products_rows = []
    for i, sku in enumerate(product_ids, 1):
        products_rows.append({'sku': sku, 'item_code': f'ITEM-{i:05d}',
                              'product_code': f'WEB-{i:05d}',
                              'product_name': f'Product {i:05d}',
                              'category': rng.choice(['Home', 'Beauty', 'Electronics', 'Apparel']),
                              'unit_cost_php': round(rng.uniform(80, 1000), 2),
                              'list_price_php': round(rng.uniform(1100, 2500), 2)})
    csv_write(output / 'inventory/product_catalog.csv', products_rows, list(products_rows[0]))

    pos_rows = []
    for i in range(1, pos + 1):
        dt = start + timedelta(days=rng.randrange(90))
        customer_idx = rng.randrange(customers)
        sku = rng.choice(product_ids)
        pos_rows.append({'receipt_id': f'POS-{i:07d}', 'line_no': 1,
                         'sale_ts': f'{dt.isoformat()}T{rng.randrange(9,21):02d}:00:00',
                         'store_id': f'STORE-{rng.randint(1,4):02d}',
                         'cust_ref': customer_ids[customer_idx] if rng.random() > 0.12 else '',
                         'sku': sku, 'qty': rng.randint(1,4),
                         'unit_price': f'{rng.uniform(500,2500):.2f}',
                         'discount_amount': f'{rng.choice([0,0,0,50,100]):.2f}'})
    csv_write(output / 'pos/sales_lines.csv', pos_rows, list(pos_rows[0]))

    online_rows = []
    for i in range(1, online + 1):
        dt = start + timedelta(days=rng.randrange(90))
        customer_idx = rng.randrange(customers)
        product_idx = rng.randrange(products)
        online_rows.append({'order_id': f'ORD-{i:07d}', 'item_no': 1,
                            'placed_at': f'{dt.isoformat()}T{rng.randrange(24):02d}:30:00',
                            'buyer_id': f'WEB-CUST-{customer_idx+1:06d}',
                            'product_code': f'WEB-{product_idx+1:05d}',
                            'quantity': rng.randint(1,3),
                            'price_php': round(rng.uniform(500,2500),2),
                            'discount_php': rng.choice([0,0,50,100]),
                            'status': rng.choices(['completed','refunded','cancelled'],[90,5,5])[0]})
    jsonl_write(output / 'ecommerce/orders.jsonl', online_rows)

    wb = Workbook()
    ws = wb.active
    ws.title = 'StockSnapshots'
    ws.append(['snapshot_date','location_id','item_code','on_hand_qty','unit_cost_php'])
    for d in range(inventory_days):
        day = start + timedelta(days=d)
        for product in products_rows:
            for loc in ['STORE-01','STORE-02','WAREHOUSE-01']:
                ws.append([day.isoformat(),loc,product['item_code'],rng.randint(0,200),product['unit_cost_php']])
    inv_path = output / 'inventory/stock_snapshots.xlsx'
    inv_path.parent.mkdir(parents=True,exist_ok=True)
    wb.save(inv_path)

    marketing_rows = []
    for c in range(1, campaigns+1):
        for d in range(90):
            marketing_rows.append({'campaign_id':f'CAMP-{c:04d}',
                                   'activity_date':(start+timedelta(days=d)).isoformat(),
                                   'channel':rng.choice(['Search','Social','Email']),
                                   'spend_php':round(rng.uniform(50,1500),2),
                                   'clicks':rng.randint(0,1000),
                                   'reported_conversions':rng.randint(0,30)})
    jsonl_write(output / 'marketing/campaign_daily.jsonl',marketing_rows)
    summary = {'seed':seed,'customers':len(crm),'products':len(products_rows),
               'pos_lines':len(pos_rows),'online_lines':len(online_rows),
               'inventory_snapshots':inventory_days*products*3,
               'marketing_daily':len(marketing_rows),
               'note':'Synthetic only. WEB-CUST-N corresponds to CUST-N by explicit simulated crosswalk; not inferred by AI.'}
    (output / 'manifest.json').write_text(json.dumps(summary,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(summary,indent=2))
    return summary

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    for name, default in [('customers',1000),('products',100),('pos',5000),('online',3000),('inventory-days',30),('campaigns',20),('seed',42)]:
        ap.add_argument('--'+name,type=int,default=default)
    a = ap.parse_args()
    if min(a.customers,a.products,a.pos,a.online,a.inventory_days,a.campaigns) < 1:
        ap.error('All row counts and inventory-days must be positive')
    generate(a.customers,a.products,a.pos,a.online,a.inventory_days,a.campaigns,a.seed)
