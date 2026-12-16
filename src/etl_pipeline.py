import pandas as pd
from database import engine
from sqlalchemy import text
from pathlib import Path

# define project directory
PROJECT_ROOT=Path(__file__).resolve().parent.parent
# extract data from the original csv

def extract_data():
    file_path=PROJECT_ROOT/"data"/"raw"/"Telco-Customer-Churn.csv"
    raw_df=pd.read_csv(file_path)
    print("Data extracted successfully")
    print("Number of records",len(raw_df))

    return raw_df

# load the extracted data into the TelcoCustomerRaw table in MYSQL Database
def load_to_staging(raw_df):
    with engine.begin() as connection:
        connection.execute(text("DELETE from telcocustomerraw"))

    # insert original data into the staging table
    raw_df.to_sql(
        name="telcocustomerraw",
        con=engine,
        if_exists="append",
        index=False
    )

print("Raw data loaded into the staging table")

# transform data i.e chaning the data type of some columns and replacing the missing values
def transform_data(raw_df):
    df=raw_df.copy()

    #convert TotalCharges column datatype into numeric
    df["TotalCharges"]=pd.to_numeric(df["TotalCharges"].str.strip(), errors="coerce")

    # replace the missing values in TotalCharges column with 0
    df["TotalCharges"]=df["TotalCharges"].fillna(0)

    print("Data Transformation completed")
    return df

# validate the tranformed data

def validate_data(df):
    #check missing values
    assert df["TotalCharges"].isna().sum()==0

    #check duplicate records
    assert df.duplicated().sum()==0

    #check customerID's are unique
    assert df["customerID"].duplicated().sum()==0

    #check expected number of columns
    assert len(df.columns)==21

    #check expected number of records
    assert len(df)==7043

    print("Data Validation Successful")

#load the transformed/cleaned data into the final table in MySQL database

def load_to_final(df):

    #delete any existing records
    with engine.begin() as connection:
        connection.execute(text("DELETE from customers"))

    df.to_sql(
        name="customers",
        con=engine,
        if_exists="append",
        index=False
    )
    print("Cleaned data loaded into Customers table")

#run automatic pipeling for ETL process
def run_pipeline():
    #extract
    raw_df=extract_data()
    #load the original data to the staging table in MYSQL database
    load_to_staging(raw_df)
    #transform data
    cleaned_df=transform_data(raw_df)
    #validate the cleaned data
    validate_data(cleaned_df)
    #load the cleaned data into the final table in MYSQL database
    load_to_final(cleaned_df)

    print("ETL pipeline completed successfully")
    
    

