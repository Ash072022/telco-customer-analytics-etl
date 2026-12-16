use TelcoCustomerAnalytics;

create table if not exists TelcoCustomerRaw(
customerID VARCHAR(20) PRIMARY KEY,
gender VARCHAR(10),
SeniorCitizen VARCHAR(5),
Partner VARCHAR(5),
Dependents VARCHAR(5),
tenure VARCHAR(10),
PhoneService VARCHAR(25),
MultipleLines VARCHAR(25),
InternetService VARCHAR(20),
OnlineSecurity VARCHAR(25),
OnlineBackup VARCHAR(25),
DeviceProtection VARCHAR(25),
TechSupport VARCHAR(25),
StreamingTV VARCHAR(25),
StreamingMovies VARCHAR(25),
Contract VARCHAR(20),
PaperlessBilling VARCHAR(5),
PaymentMethod VARCHAR(35),
MonthlyCharges VARCHAR(20),
TotalCharges VARCHAR(30),
Churn VARCHAR(5)
)


create table if not exists Customers(
customerID VARCHAR(20) PRIMARY KEY,
gender VARCHAR(10),
SeniorCitizen TINYINT,
Partner VARCHAR(5),
Dependents VARCHAR(5),
tenure INT,
PhoneService VARCHAR(25),
MultipleLines VARCHAR(25),
InternetService VARCHAR(20),
OnlineSecurity VARCHAR(25),
OnlineBackup VARCHAR(25),
DeviceProtection VARCHAR(25),
TechSupport VARCHAR(25),
StreamingTV VARCHAR(25),
StreamingMovies VARCHAR(25),
Contract VARCHAR(20),
PaperlessBilling VARCHAR(5),
PaymentMethod VARCHAR(35),
MonthlyCharges DECIMAL(10,2),
TotalCharges DECIMAL(10,2),
Churn VARCHAR(5)
)

show TABLES;

describe telcocustomerraw;

describe customers;