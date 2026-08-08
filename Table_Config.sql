CREATE TABLE dbo.TableConfig
(
    table_schema      VARCHAR(50)  NOT NULL,
    table_name        VARCHAR(100) NOT NULL,
    source_type       VARCHAR(20)  NOT NULL,
    source_container  VARCHAR(50)  NOT NULL,
    target_layer      VARCHAR(20)  NOT NULL,
    is_active         BIT          NOT NULL
);

SELECT *
FROM dbo.TableConfig;

SELECT COLUMN_NAME
FROM INFORMATION_SCHEMA.COLUMNS
WHERE TABLE_NAME = 'TableConfig';


INSERT INTO dbo.TableConfig
(table_schema,
 table_name,
 source_type,
 source_container,
 target_layer,
 is_active)

VALUES

('dbo','MARA','SAP','sap-source','Silver',1),

('dbo','VBRK','SAP','sap-source','Silver',1),

('dbo','VBAP','SAP','sap-source','Silver',1),

('dbo','INVOICE_LINE_ITEM','SQL','SourceSQLDB','Gold',1),

('dbo','PRODUCING_STAT_RATIO_DETAIL','SQL','SourceSQLDB','Gold',1),

('dbo','COSTLIST','SQL','SourceSQLDB','Gold',1);


CREATE TABLE dbo.INVOICE_LINE_ITEM
(
    record_id INT IDENTITY(1,1) PRIMARY KEY,

    document_no VARCHAR(30),

    item_no INT,

    material_no VARCHAR(50),

    material_desc VARCHAR(200),

    plant VARCHAR(20),

    storage_location VARCHAR(20),

    company_code VARCHAR(10),

    sales_org VARCHAR(10),

    customer_id VARCHAR(30),

    quantity DECIMAL(18,2),

    unit_price DECIMAL(18,2),

    total_amount DECIMAL(18,2),

    currency VARCHAR(5),

    volume_metric DECIMAL(18,2),

    created_date DATETIME,

    last_updated DATETIME,

    source_system VARCHAR(20)
);

CREATE TABLE dbo.PRODUCING_STAT_RATIO_DETAIL
(
    record_id INT IDENTITY(1,1) PRIMARY KEY,

    document_no VARCHAR(30),

    item_no INT,

    material_no VARCHAR(50),

    material_desc VARCHAR(200),

    plant VARCHAR(20),

    storage_location VARCHAR(20),

    company_code VARCHAR(10),

    sales_org VARCHAR(10),

    customer_id VARCHAR(30),

    quantity DECIMAL(18,2),

    unit_price DECIMAL(18,2),

    total_amount DECIMAL(18,2),

    currency VARCHAR(5),

    volume_metric DECIMAL(18,2),

    created_date DATETIME,

    last_updated DATETIME,

    source_system VARCHAR(20)
);



CREATE TABLE dbo.COSTLIST
(
    record_id INT IDENTITY(1,1) PRIMARY KEY,

    document_no VARCHAR(30),

    item_no INT,

    material_no VARCHAR(50),

    material_desc VARCHAR(200),

    plant VARCHAR(20),

    storage_location VARCHAR(20),

    company_code VARCHAR(10),

    sales_org VARCHAR(10),

    customer_id VARCHAR(30),

    quantity DECIMAL(18,2),

    unit_price DECIMAL(18,2),

    total_amount DECIMAL(18,2),

    currency VARCHAR(5),

    volume_metric DECIMAL(18,2),

    created_date DATETIME,

    last_updated DATETIME,

    source_system VARCHAR(20)
);



SELECT TABLE_NAME
FROM INFORMATION_SCHEMA.TABLES
WHERE TABLE_TYPE='BASE TABLE';



SELECT
    table_schema,
    table_name,
    source_type,
    target_layer
FROM dbo.TableConfig;

UPDATE dbo.TableConfig
SET table_schema = 'SAP'
WHERE source_type = 'SAP';


SELECT COUNT(*) AS TotalRows
FROM dbo.COSTLIST;

SELECT COUNT(*) AS TotalRows
FROM dbo.INVOICE_LINE_ITEM;

SELECT COUNT(*) AS TotalRows
FROM dbo.PRODUCING_STAT_RATIO_DETAIL;

SELECT COUNT(*) FROM dbo.COSTLIST;


SELECT TABLE_SCHEMA, TABLE_NAME
FROM INFORMATION_SCHEMA.TABLES
WHERE TABLE_TYPE = 'BASE TABLE'
ORDER BY TABLE_SCHEMA, TABLE_NAME;

SELECT COUNT(*) AS COSTLIST_COUNT
FROM dbo.COSTLIST;

SELECT COUNT(*) AS INVOICE_LINE_ITEM_COUNT
FROM dbo.INVOICE_LINE_ITEM;

SELECT COUNT(*) AS PRODUCING_STAT_RATIO_DETAIL_COUNT
FROM dbo.PRODUCING_STAT_RATIO_DETAIL;

EXEC sp_help 'dbo.COSTLIST';


SELECT
    COLUMN_NAME,
    DATA_TYPE
FROM INFORMATION_SCHEMA.COLUMNS
WHERE TABLE_NAME = 'COSTLIST'
ORDER BY ORDINAL_POSITION;

SELECT
    COLUMN_NAME,
    DATA_TYPE
FROM INFORMATION_SCHEMA.COLUMNS
WHERE TABLE_NAME = 'INVOICE_LINE_ITEM'
ORDER BY ORDINAL_POSITION;


SELECT
    COLUMN_NAME,
    DATA_TYPE
FROM INFORMATION_SCHEMA.COLUMNS
WHERE TABLE_NAME = 'PRODUCING_STAT_RATIO_DETAIL'
ORDER BY ORDINAL_POSITION;

DROP TABLE IF EXISTS dbo.COSTLIST;
DROP TABLE IF EXISTS dbo.INVOICE_LINE_ITEM;
DROP TABLE IF EXISTS dbo.PRODUCING_STAT_RATIO_DETAIL;


----------------------------------------------------
-- COSTLIST
----------------------------------------------------
CREATE TABLE dbo.COSTLIST
(
    cost_id INT PRIMARY KEY,
    material_no NVARCHAR(50) NOT NULL,
    vendor NVARCHAR(100),
    unit_cost DECIMAL(18,2),
    freight_cost DECIMAL(18,2),
    labor_cost DECIMAL(18,2),
    overhead_cost DECIMAL(18,2),
    total_cost DECIMAL(18,2),
    currency NVARCHAR(10),
    plant NVARCHAR(20),
    effective_date DATETIME2,
    volume_metric DECIMAL(18,2),
    created_date DATETIME2,
    last_updated DATETIME2,
    status NVARCHAR(20)
);

----------------------------------------------------
-- INVOICE_LINE_ITEM
----------------------------------------------------
CREATE TABLE dbo.INVOICE_LINE_ITEM
(
    invoice_id INT PRIMARY KEY,
    invoice_number NVARCHAR(50),
    customer_id NVARCHAR(50),
    material_no NVARCHAR(50),
    quantity DECIMAL(18,2),
    unit_price DECIMAL(18,2),
    tax DECIMAL(18,2),
    total_amount DECIMAL(18,2),
    invoice_date DATETIME2,
    due_date DATETIME2,
    invoice_status NVARCHAR(30),
    currency NVARCHAR(10),
    volume_metric DECIMAL(18,2),
    created_date DATETIME2,
    last_updated DATETIME2
);

----------------------------------------------------
-- PRODUCING_STAT_RATIO_DETAIL
----------------------------------------------------
CREATE TABLE dbo.PRODUCING_STAT_RATIO_DETAIL
(
    production_id INT PRIMARY KEY,
    plant NVARCHAR(20),
    machine_id NVARCHAR(50),
    production_date DATETIME2,
    shift NVARCHAR(20),
    efficiency_ratio DECIMAL(10,4),
    rejection_ratio DECIMAL(10,4),
    output_quantity DECIMAL(18,2),
    downtime_minutes INT,
    operator NVARCHAR(100),
    volume_metric DECIMAL(18,2),
    created_date DATETIME2,
    last_updated DATETIME2,
    remarks NVARCHAR(255),
    status NVARCHAR(20)
);


SELECT
    TABLE_NAME,
    COLUMN_NAME,
    DATA_TYPE
FROM INFORMATION_SCHEMA.COLUMNS
WHERE TABLE_NAME IN
(
'COSTLIST',
'INVOICE_LINE_ITEM',
'PRODUCING_STAT_RATIO_DETAIL'
)
ORDER BY TABLE_NAME, ORDINAL_POSITION;


TRUNCATE TABLE dbo.COSTLIST;
TRUNCATE TABLE dbo.INVOICE_LINE_ITEM;
TRUNCATE TABLE dbo.PRODUCING_STAT_RATIO_DETAIL;


SELECT COUNT(*) AS COSTLIST_COUNT
FROM dbo.COSTLIST;

SELECT COUNT(*) AS INVOICE_LINE_ITEM_COUNT
FROM dbo.INVOICE_LINE_ITEM;

SELECT COUNT(*) AS PRODUCING_STAT_RATIO_DETAIL_COUNT
FROM dbo.PRODUCING_STAT_RATIO_DETAIL;


EXEC sp_help 'dbo.COSTLIST';

CREATE TABLE dbo.SqlTableConfig
(
    table_schema      NVARCHAR(50),
    table_name        NVARCHAR(100),
    target_database   NVARCHAR(100),
    is_active         BIT
);

INSERT INTO dbo.SqlTableConfig
(table_schema, table_name, target_database, is_active)
VALUES
('dbo','COSTLIST','TargetSQLDB2',1),
('dbo','INVOICE_LINE_ITEM','TargetSQLDB2',1),
('dbo','PRODUCING_STAT_RATIO_DETAIL','TargetSQLDB2',1);

SELECT *
FROM dbo.SqlTableConfig;

SELECT
    MIN(last_updated) AS MinDate,
    MAX(last_updated) AS MaxDate,
    COUNT(*) AS TotalRows
FROM dbo.COSTLIST;


SELECT
    MIN(last_updated) AS MinDate,
    MAX(last_updated) AS MaxDate,
    COUNT(*) AS TotalRows
FROM dbo.INVOICE_LINE_ITEM;

SELECT
    MIN(last_updated) AS MinDate,
    MAX(last_updated) AS MaxDate,
    COUNT(*) AS TotalRows
FROM dbo.PRODUCING_STAT_RATIO_DETAIL;