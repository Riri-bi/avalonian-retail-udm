-- Logical source contract: POS is represented as PostgreSQL in the case study.
CREATE TABLE IF NOT EXISTS raw_pos.sales_lines (
    receipt_id TEXT NOT NULL,
    line_no INTEGER NOT NULL,
    sale_ts TIMESTAMP NOT NULL,
    store_id TEXT NOT NULL,
    cust_ref TEXT,
    sku TEXT NOT NULL,
    qty INTEGER NOT NULL,
    unit_price NUMERIC(12,2) NOT NULL,
    discount_amount NUMERIC(12,2) NOT NULL,
    PRIMARY KEY (receipt_id, line_no)
);
