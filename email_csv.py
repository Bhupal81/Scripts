import pandas as pd

import time
import math
import openpyxl

df_leads = pd.read_csv(r'C:/Users/B R Patil/Documents/ScriptsBhupal/EdCash/Email_Marketing_Email_leads.csv')
df_customer = pd.read_csv(r'C:/Users/B R Patil/Documents/ScriptsBhupal/EdCash/Email_Marketing_Customer_list.csv')
df_freemium = pd.read_csv(r'C:/Users/B R Patil/Documents/ScriptsBhupal/EdCash/webinar_freemium.csv')    #Constant file

print(df_leads)
print(df_customer)
print(df_freemium)

df_leads_email = df_leads[['customer_email']]
df_customer_email = df_customer[['customer_email']]
df_freemium_email = df_freemium.rename(columns={'Email': 'customer_email'})

concatenated_df = pd.concat([df_leads_email, df_customer_email, df_freemium_email], axis=0)

print(concatenated_df)

concatenated_df.reset_index(drop=True, inplace=True)
concatenated_df['customer_email'] = concatenated_df['customer_email'].str.strip()
concatenated_df['customer_email'] = concatenated_df['customer_email'].str.lower()

print(concatenated_df)

concatenated_df.drop_duplicates(inplace=True)

concatenated_df.reset_index(drop=True, inplace=True)

concatenated_df.to_csv('concatenated_data.csv', index=False)

print(concatenated_df)

df = pd.read_csv(r'C:/Users/B R Patil/Documents/ScriptsBhupal/concatenated_data.csv') # give concatenated file path

# Define the number of rows per split file
rows_per_split = 39999  # Adjust this value according to your requirements

# Calculate the total number of splits neede
total_splits = (len(concatenated_df) // rows_per_split) + 1
start_index = 1
for i in range(total_splits):
        end_index = min(start_index + rows_per_split, len(concatenated_df))
        split_df = concatenated_df.iloc[start_index:end_index]
        split_df.to_csv(f'Email_{i + 1}.csv', index=False)
        start_index = end_index 