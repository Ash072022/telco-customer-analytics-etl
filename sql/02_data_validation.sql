-- check staging table
select COUNT(*) from telcocustomerraw;

-- check the final table
select COUNT(*) from customers;

-- checking the column values in the final table
select * from customers limit 10;

-- checking any missing values in the final table for TotalCharges column
select count(*) from customers where TotalCharges is null ;