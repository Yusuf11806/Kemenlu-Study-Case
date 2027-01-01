CREATE DATABASE kemlu_trade_db;
USE kemlu_trade_db;
/*
if not exist used if only user never made the database so that if user accidently run the sql there wont be an error
*/
CREATE TABLE IF NOT EXISTS trade_data ( 
    id INT AUTO_INCREMENT PRIMARY KEY,
    Reporter_Code INT NOT NULL,
    Partner_Code INT NOT NULL,
    Partner VARCHAR(100) NOT NULL,
    HS_Code VARCHAR(10) NOT NULL,
    Produk_Label VARCHAR(255) NOT NULL,
    Year INT NOT NULL,
    Trade_Flow VARCHAR(10) NOT NULL,
    Trade_Value DOUBLE NOT NULL DEFAULT 0,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    UNIQUE KEY uq_trade_record (Reporter_Code, Partner_Code, HS_Code, Year, Trade_Flow)
);
CREATE TABLE ingestion_logs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    Year INT NOT NULL,
    Trade_Flow VARCHAR(10) NOT NULL,
    Rows_Inserted INT NOT NULL DEFAULT 0,
    Status VARCHAR(20) NOT NULL,
    Message VARCHAR(255),
    logged_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
