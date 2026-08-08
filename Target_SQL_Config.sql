SELECT DB_NAME() AS CurrentDatabase;

SELECT TABLE_NAME
FROM INFORMATION_SCHEMA.TABLES
WHERE TABLE_TYPE = 'BASE TABLE'
ORDER BY TABLE_NAME;


SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[COSTLIST](
	[cost_id] [int] NOT NULL,
	[material_no] [nvarchar](50) NOT NULL,
	[vendor] [nvarchar](100) NULL,
	[unit_cost] [decimal](18, 2) NULL,
	[freight_cost] [decimal](18, 2) NULL,
	[labor_cost] [decimal](18, 2) NULL,
	[overhead_cost] [decimal](18, 2) NULL,
	[total_cost] [decimal](18, 2) NULL,
	[currency] [nvarchar](10) NULL,
	[plant] [nvarchar](20) NULL,
	[effective_date] [datetime2](7) NULL,
	[volume_metric] [decimal](18, 2) NULL,
	[created_date] [datetime2](7) NULL,
	[last_updated] [datetime2](7) NULL,
	[status] [nvarchar](20) NULL
) ON [PRIMARY]
GO
ALTER TABLE [dbo].[COSTLIST] ADD PRIMARY KEY CLUSTERED 
(
	[cost_id] ASC
)WITH (STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ONLINE = OFF, OPTIMIZE_FOR_SEQUENTIAL_KEY = OFF) ON [PRIMARY]
GO


SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[INVOICE_LINE_ITEM](
	[invoice_id] [int] NOT NULL,
	[invoice_number] [nvarchar](50) NULL,
	[customer_id] [nvarchar](50) NULL,
	[material_no] [nvarchar](50) NULL,
	[quantity] [decimal](18, 2) NULL,
	[unit_price] [decimal](18, 2) NULL,
	[tax] [decimal](18, 2) NULL,
	[total_amount] [decimal](18, 2) NULL,
	[invoice_date] [datetime2](7) NULL,
	[due_date] [datetime2](7) NULL,
	[invoice_status] [nvarchar](30) NULL,
	[currency] [nvarchar](10) NULL,
	[volume_metric] [decimal](18, 2) NULL,
	[created_date] [datetime2](7) NULL,
	[last_updated] [datetime2](7) NULL
) ON [PRIMARY]
GO
ALTER TABLE [dbo].[INVOICE_LINE_ITEM] ADD PRIMARY KEY CLUSTERED 
(
	[invoice_id] ASC
)WITH (STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ONLINE = OFF, OPTIMIZE_FOR_SEQUENTIAL_KEY = OFF) ON [PRIMARY]
GO



SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[PRODUCING_STAT_RATIO_DETAIL](
	[production_id] [int] NOT NULL,
	[plant] [nvarchar](20) NULL,
	[machine_id] [nvarchar](50) NULL,
	[production_date] [datetime2](7) NULL,
	[shift] [nvarchar](20) NULL,
	[efficiency_ratio] [decimal](10, 4) NULL,
	[rejection_ratio] [decimal](10, 4) NULL,
	[output_quantity] [decimal](18, 2) NULL,
	[downtime_minutes] [int] NULL,
	[operator] [nvarchar](100) NULL,
	[volume_metric] [decimal](18, 2) NULL,
	[created_date] [datetime2](7) NULL,
	[last_updated] [datetime2](7) NULL,
	[remarks] [nvarchar](255) NULL,
	[status] [nvarchar](20) NULL
) ON [PRIMARY]
GO
ALTER TABLE [dbo].[PRODUCING_STAT_RATIO_DETAIL] ADD PRIMARY KEY CLUSTERED 
(
	[production_id] ASC
)WITH (STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ONLINE = OFF, OPTIMIZE_FOR_SEQUENTIAL_KEY = OFF) ON [PRIMARY]
GO



SELECT TABLE_NAME
FROM INFORMATION_SCHEMA.TABLES
WHERE TABLE_TYPE = 'BASE TABLE'
ORDER BY TABLE_NAME;


SELECT COUNT(*) AS TotalRows
FROM dbo.COSTLIST;

SELECT COUNT(*) AS TotalRows
FROM dbo.INVOICE_LINE_ITEM;

SELECT COUNT(*) AS TotalRows
FROM dbo.PRODUCING_STAT_RATIO_DETAIL;

TRUNCATE TABLE dbo.COSTLIST;

TRUNCATE TABLE dbo.INVOICE_LINE_ITEM;

TRUNCATE TABLE dbo.PRODUCING_STAT_RATIO_DETAIL;

SELECT COUNT(*) FROM dbo.COSTLIST;

SELECT COUNT(*) FROM dbo.INVOICE_LINE_ITEM;

SELECT COUNT(*) FROM dbo.PRODUCING_STAT_RATIO_DETAIL;