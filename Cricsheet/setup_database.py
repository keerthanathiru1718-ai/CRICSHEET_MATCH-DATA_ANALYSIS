import mysql.connector as db
from mysql.connector import Error
import pandas as pd
import os
import numpy as np
import time

# Configuration
DB_CONFIG = {
    'user': 'root',
    'password': '123456',
    'host': 'localhost',
    'database': 'cricsheet',
    'connect_timeout': 60
}

def create_connection():
    try:
        connection = db.connect(**DB_CONFIG)
        return connection
    except Error as e:
        print(f"Error connecting to database: {e}")
        return None

def create_table_info(cursor, file_name):
    query = f"""
        CREATE TABLE IF NOT EXISTS `{file_name}` 
        (
            Date VARCHAR(255),
            Match_Number INT,
            City VARCHAR(255),
            Venue VARCHAR(255),
            Season VARCHAR(4),  
            Name VARCHAR(255),
            Match_Type VARCHAR(255),
            Total_Overs INT,
            Teams_Participated VARCHAR(255),
            Team_1 VARCHAR(255),
            Team_2 VARCHAR(255),
            Team_Type VARCHAR(255),
            Toss_Winner VARCHAR(255),
            Choose_To VARCHAR(255),
            Match_Winner VARCHAR(255),
            Match_Result VARCHAR(255),
            Win_By_Runs VARCHAR(255),
            Win_By_Wickets VARCHAR(255),
            Win_By_Innings VARCHAR(255),
            Man_Of_Match VARCHAR(255)
        )
    """
    try:
        cursor.execute(query)
        print(f"Table `{file_name}` created (if not exists).")
    except Error as e:
        print(f"Error creating table {file_name}: {e}")

def insert_table_info(connection, cursor, file_name, data_frame):
    try:
        # Check if table already has data
        cursor.execute(f"SELECT COUNT(*) FROM `{file_name}`")
        if cursor.fetchone()[0] > 0:
            print(f"Table `{file_name}` already contains data. Skipping insertion.")
            return

        data_frame = data_frame.loc[:, ~data_frame.columns.str.contains('^Unnamed')]
        data_frame = data_frame.loc[:, data_frame.columns.notnull()]
        
        cursor.execute(f"DESCRIBE `{file_name}`")
        table_columns = [col[0] for col in cursor.fetchall()]
        
        valid_columns = [col for col in data_frame.columns if col in table_columns]
        df_to_insert = data_frame[valid_columns].copy()
        df_to_insert = df_to_insert.replace({np.nan: None})
        
        columns_str = ', '.join([f"`{col}`" for col in df_to_insert.columns])
        placeholders = ', '.join(['%s'] * len(df_to_insert.columns))
        insert_query = f"INSERT INTO `{file_name}` ({columns_str}) VALUES ({placeholders})"

        data_to_insert = [tuple(x) for x in df_to_insert.values]
        
        # Use a smaller batch size to prevent connection loss
        batch_size = 5000
        for i in range(0, len(data_to_insert), batch_size):
            batch = data_to_insert[i:i+batch_size]
            try:
                cursor.executemany(insert_query, batch)
                connection.commit()
            except Error as e:
                print(f"Error in batch {i}: {e}. Retrying...")
                time.sleep(2)
                connection.ping(reconnect=True)
                cursor.executemany(insert_query, batch)
                connection.commit()
        
        print(f"Inserted {len(data_to_insert)} rows into `{file_name}`.")
    
    except Error as e:
        print(f"Error inserting into `{file_name}`: {e}")

def create_table_innings(cursor, file_name):
    query = f"""
        CREATE TABLE IF NOT EXISTS `{file_name}` 
        (
            `Team` VARCHAR(255),
            `Over` INT,
            `Batter` VARCHAR(255),
            `Bowler` VARCHAR(255),
            `Non_striker` VARCHAR(255),
            `Batter_runs` INT,
            `Extras` INT,
            `Total_runs` INT,
            `Type` VARCHAR(255),
            `Player_Out` VARCHAR(255),
            `Fielder_Name` VARCHAR(255),
            `Powerplay_Type` VARCHAR(255),
            `Target_Runs` INT,
            `Target_Overs` INT
        )
    """
    try:
        cursor.execute(query)
        print(f"Table `{file_name}` created (if not exists).")
    except Error as e:
        print(f"Error creating table `{file_name}`: {e}")

def insert_table_innings(connection, cursor, file_name, data_frame):
    try:
        # Check if table already has data
        cursor.execute(f"SELECT COUNT(*) FROM `{file_name}`")
        if cursor.fetchone()[0] > 0:
            print(f"Table `{file_name}` already contains data. Skipping insertion.")
            return

        data_frame = data_frame.loc[:, ~data_frame.columns.str.contains('^Unnamed')]
        data_frame = data_frame.loc[:, data_frame.columns.notnull()]
        
        cursor.execute(f"DESCRIBE `{file_name}`")
        table_columns = [col[0] for col in cursor.fetchall()]
        
        valid_columns = [col for col in data_frame.columns if col in table_columns]
        df_to_insert = data_frame[valid_columns].copy()
        df_to_insert = df_to_insert.replace({np.nan: None})

        columns_str = ", ".join([f"`{col}`" for col in df_to_insert.columns])  
        placeholders = ", ".join(["%s"] * len(df_to_insert.columns))
        insert_query = f"INSERT INTO `{file_name}` ({columns_str}) VALUES ({placeholders})"
    
        data_to_insert = [tuple(x) for x in df_to_insert.values]
        
        # Significant dataset size (250k+ rows) requires chunking
        batch_size = 10000
        for i in range(0, len(data_to_insert), batch_size):
            batch = data_to_insert[i:i+batch_size]
            try:
                cursor.executemany(insert_query, batch)
                connection.commit()
            except Error as e:
                print(f"Error in batch {i}: {e}. Retrying...")
                time.sleep(2)
                connection.ping(reconnect=True)
                cursor.executemany(insert_query, batch)
                connection.commit()
        
        print(f"Inserted {len(data_to_insert)} rows into `{file_name}`.")
    
    except Error as e:
        print(f"Error inserting into `{file_name}`: {e}")

def process_datasets():
    print("Starting process_datasets...")
    connection = create_connection()
    if not connection:
        return

    cursor = connection.cursor()

    # Disable constraints to speed up (if any)
    # cursor.execute("SET FOREIGN_KEY_CHECKS = 0;")

    # General Datasets
    folder_path_general = 'PreProcessed_General_Datasets'
    if os.path.exists(folder_path_general):
        csv_files = [file for file in os.listdir(folder_path_general) if file.endswith('.csv')]
        for csv_file in csv_files:
            table_name = os.path.splitext(csv_file)[0].replace(' ', '_').replace('-', '_')
            print(f"Processing General Dataset: {csv_file}")
            create_table_info(cursor, table_name)
            
            # Use smaller chunks to load into memory if needed, but here we load fully then batch insert
            file_path = os.path.join(folder_path_general, csv_file)
            data = pd.read_csv(file_path)
            insert_table_info(connection, cursor, table_name, data)
    
    # Innings Datasets
    folder_path_innings = 'PreProcessed_Innings_Datasets'
    if os.path.exists(folder_path_innings):
        csv_files = [f for f in os.listdir(folder_path_innings) if f.endswith('.csv')]
        for csv_file in csv_files:
            table_name = os.path.splitext(csv_file)[0].replace(' ', '_').replace('-', '_')
            print(f"Processing Innings Dataset: {csv_file}")
            create_table_innings(cursor, table_name)

            file_path = os.path.join(folder_path_innings, csv_file)
            # For very large files, read in chunks to save memory
            data = pd.read_csv(file_path) 
            insert_table_innings(connection, cursor, table_name, data)

    # cursor.execute("SET FOREIGN_KEY_CHECKS = 1;")
    cursor.close()
    connection.close()
    print("Database setup completed.")

if __name__ == "__main__":
    process_datasets()
