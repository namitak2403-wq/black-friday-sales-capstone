CREATE DATABASE IF NOT EXISTS black_friday_sales;

USE black_friday_sales;

USE black_friday_sales;

CREATE TABLE IF NOT EXISTS black_friday_data (

    User_ID INT UNSIGNED NOT NULL,

    Product_ID VARCHAR(10) NOT NULL,

    Gender CHAR(1) NOT NULL,

    Age VARCHAR(10) NOT NULL,

    Occupation TINYINT UNSIGNED NOT NULL,

    City_Category CHAR(1) NOT NULL,

    Stay_In_Current_City_Years TINYINT UNSIGNED NOT NULL,

    Marital_Status TINYINT(1) NOT NULL,

    Product_Category_1 TINYINT UNSIGNED NOT NULL,

    Product_Category_2 TINYINT UNSIGNED DEFAULT NULL,

    Product_Category_3 TINYINT UNSIGNED DEFAULT NULL,

    Purchase INT UNSIGNED NOT NULL,

    PRIMARY KEY (User_ID, Product_ID),

    CONSTRAINT chk_purchase_positive CHECK (Purchase > 0),

    CONSTRAINT chk_marital_status CHECK (Marital_Status IN (0, 1)),

    CONSTRAINT chk_gender CHECK (Gender IN ('M', 'F')),

    CONSTRAINT chk_city_category CHECK (City_Category IN ('A', 'B', 'C'))

) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

USE black_friday_sales;

-- to make Table in fresh state

TRUNCATE TABLE black_friday_data;

-- Step 3: Database Design and Table Creation (SQL DDL)

-- Load Cleaned CSV into Table
-- Ensure file is placed in your MySQL server uploads path (e.g., C:/ProgramData/MySQL/MySQL Server 8.0/Uploads/)
LOAD DATA INFILE 'C:/ProgramData/MySQL/MySQL Server 8.0/Uploads/Cleaned_Black_Friday_Data.csv'

INTO TABLE black_friday_data

FIELDS TERMINATED BY ',' 

ENCLOSED BY '"'

LINES TERMINATED BY '\r\n'

IGNORE 1 ROWS

(

    User_ID,

    Product_ID,

    Gender,

    Age,

    Occupation,

    City_Category,

    Stay_In_Current_City_Years,

    Marital_Status,

    Product_Category_1,

    @cat2,

    @cat3,

    Purchase

)

SET 
    Product_Category_2 = IF(TRIM(@cat2) = '' OR @cat2 IS NULL, 0, @cat2),
    Product_Category_3 = IF(TRIM(@cat3) = '' OR @cat3 IS NULL, 0, @cat3);

-- Sanity Check Queries
SELECT 
	
    COUNT(*) AS total_rows,
   
    COUNT(DISTINCT User_ID) AS total_users,

    COUNT(DISTINCT Product_ID) AS total_products,
    
	SUM(Purchase) AS total_revenue,
    
    MIN(Purchase) AS min_purchase,

    MAX(Purchase) AS max_purchase,

    ROUND(AVG(Purchase), 2) AS avg_purchase

FROM black_friday_data;


-- Total Transactions (Should equal 550,068)
SELECT COUNT(*) AS total_transactions FROM black_friday_data;


USE black_friday_sales;

SELECT * FROM black_friday_data LIMIT 10;

USE black_friday_sales;

-- 1. Customer Demographics View
CREATE OR REPLACE VIEW customer_info AS
SELECT DISTINCT 
    User_ID, 
    Gender, 
    Age, 
    Occupation, 
    City_Category, 
    Stay_In_Current_City_Years, 
    Marital_Status
FROM black_friday_data;

-- 2. Product Catalog View
CREATE OR REPLACE VIEW product_info AS
SELECT DISTINCT 
    Product_ID, 
    Product_Category_1, 
    Product_Category_2, 
    Product_Category_3
FROM black_friday_data;

-- 3. Transaction Data View
CREATE OR REPLACE VIEW transaction_data AS
SELECT 
    User_ID, 
    Product_ID, 
    Purchase
FROM black_friday_data;

-- Check table column data types and key constraints
DESCRIBE black_friday_data;

-- Check explicit indexes and unique constraints
SHOW INDEX FROM black_friday_data;