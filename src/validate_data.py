"""Basic Phase 1 contract and referential integrity checks."""
import csv
import json
from pathlib import Path
from openpyxl import load_workbook
BASE = Path(__file__).resolve().parents[1] / 'data' / 'generated'

def load_csv(p):
    with p.open(newline='',encoding='utf-8') as f:
        return list(csv.DictReader(f))

def load_jsonl(p):
    with p.open(encoding='utf-8') as f:
        return [json.loads(line) for line in f if line.strip()]

def validate(base=BASE):
    manifest = json.loads((base/'manifest.json').read_text())
    crm = load_csv(base/'crm/customers.csv')
    products = load_csv(base/'inventory/product_catalog.csv')
    pos = load_csv(base/'pos/sales_lines.csv')
    online = load_jsonl(base/'ecommerce/orders.jsonl')
    marketing = load_jsonl(base/'marketing/campaign_daily.jsonl')
    wb = load_workbook(base/'inventory/stock_snapshots.xlsx',read_only=True,data_only=True)
    inv_count = wb['StockSnapshots'].max_row - 1
    wb.close()
    assert len(crm)==manifest['customers']
    assert len(products)==manifest['products']
    assert len(pos)==manifest['pos_lines']
    assert len(online)==manifest['online_lines']
    assert len(marketing)==manifest['marketing_daily']
    assert inv_count==manifest['inventory_snapshots']
    assert len({r['customer_id'] for r in crm})==len(crm)
    assert len({r['sku'] for r in products})==len(products)
    assert len({(r['receipt_id'],r['line_no']) for r in pos})==len(pos)
    assert len({(r['order_id'],r['item_no']) for r in online})==len(online)
    assert len({(r['campaign_id'],r['activity_date']) for r in marketing})==len(marketing)
    assert {r['sku'] for r in pos} <= {r['sku'] for r in products}
    assert {r['product_code'] for r in online} <= {r['product_code'] for r in products}
    assert {r['cust_ref'] for r in pos if r['cust_ref']} <= {r['customer_id'] for r in crm}
    assert all(r['buyer_id'].startswith('WEB-CUST-') for r in online)
    print('PASS: source counts, primary keys, and cross-source product/customer references')

if __name__ == '__main__':
    validate()
