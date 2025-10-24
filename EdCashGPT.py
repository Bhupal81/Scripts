import pandas as pd
import sys

try:
    # Load CSV files
    df_leads = pd.read_csv(r'C:/Users/B R Patil/Documents/ScriptsBhupal/EdCash/Email_Marketing_-_Email_leads.csv')
    df_customer = pd.read_csv(r'C:/Users/B R Patil/Documents/ScriptsBhupal/EdCash/Email_Marketing-_Customer_list.csv')
    df_freemium = pd.read_csv(r'C:/Users/B R Patil/Documents/ScriptsBhupal/EdCash/webinar_freemium.csv')  # Constant file

    # Extract email columns
    df_leads_email = df_leads[['customer_email']]
    df_customer_email = df_customer[['customer_email']]
    df_freemium_email = df_freemium.rename(columns={'Email': 'customer_email'})[['customer_email']]

    # Concatenate all emails
    concatenated_df = pd.concat([df_leads_email, df_customer_email, df_freemium_email], axis=0)

    # Clean emails
    concatenated_df['customer_email'] = concatenated_df['customer_email'].str.strip().str.lower()

    # Remove duplicates
    concatenated_df.drop_duplicates(inplace=True)
    concatenated_df.reset_index(drop=True, inplace=True)

    # Save combined file
    concatenated_df.to_csv('concatenated_data.csv', index=False)

    # ✅ Split into multiple files
    rows_per_split = 39999  # max rows per file
    total_splits = (len(concatenated_df) // rows_per_split) + 1
    start_index = 0

    for i in range(total_splits):
        end_index = min(start_index + rows_per_split, len(concatenated_df))
        split_df = concatenated_df.iloc[start_index:end_index]
        if not split_df.empty:
            split_df.to_csv(f'Email_{i + 1}.csv', index=False)
        start_index = end_index

    # ✅ Summary report
    print("\n📊 Summary Report:")
    print(f"✅ Total unique emails: {len(concatenated_df)}")
    print(f"✅ Files created: {total_splits}")
    print("✅ Output files: Email_1.csv, Email_2.csv, ...")

except FileNotFoundError as fnf_error:
    print(f"❌ File not found: {fnf_error}")
    sys.exit(1)
except KeyError as key_error:
    print(f"❌ Missing expected column: {key_error}")
    sys.exit(1)
except Exception as e:
    print(f"❌ An error occurred: {e}")
    sys.exit(1)