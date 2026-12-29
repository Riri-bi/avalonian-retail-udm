-- SQL Server source schema reference; source is emulated by CRM CSV in Phase 1.
CREATE TABLE dbo.Customers (
    customer_id VARCHAR(32) NOT NULL PRIMARY KEY,
    full_name NVARCHAR(160) NOT NULL,
    email NVARCHAR(254) NULL,
    loyalty_tier VARCHAR(20) NOT NULL,
    created_at DATETIME2 NOT NULL
);
