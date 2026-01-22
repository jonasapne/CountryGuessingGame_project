"""
Data cleaning and dataset preparation for country guessing game.
Reads raw data files, cleans and merges them, and creates
datasets for different difficulty levels.

moduleauthor: Jonas Apneseth
"""
import pandas as pd
import os


def clean_data():
    """Load, clean, and merge country data from multiple sources.
    
    Reads country coordinates from countries.csv and UN country list from
    un_countries_193.csv, removes duplicate columns, and performs an inner merge
    to keep only UN-recognized countries.
    
    Returns:
        None: Writes cleaned data to 'countries_cleaned.csv'
    
    Files used:
        - Data/countries.csv: Contains country coordinates
        - Data/un_countries_193.csv: Contains UN country list
    
    Files created:
        - countries_cleaned.csv: Cleaned data with ID, COUNTRY, LONGITUDE, LATITUDE
    """
    df = pd.read_csv("Data/countries.csv")
    df2 = pd.read_csv("Data/un_countries_193.csv")

    df.drop(columns = [df.columns[3], df.columns[4], df.columns[5]], inplace=True)
    df.rename(columns={'country': 'COUNTRY', 'longitude': 'LONGITUDE', 'latitude': 'LATITUDE'}, inplace=True)
    df.insert(0, "COUNTRY", df.pop("COUNTRY"))
    
    df2.rename(columns={'Country': 'COUNTRY'}, inplace=True)

    df = pd.merge(df, df2[['COUNTRY']], on=['COUNTRY'], how='inner')
    df.sort_values(by='COUNTRY', inplace=True)
 
    df.insert(0, 'ID', range(len(df)))
    
    return df.to_csv("countries_cleaned.csv", index=False)

def add_population_and_capitals():
    """Merge population and capital data with cleaned country data.
    
    Reads cleaned country data and world population CSV, then performs an inner merge
    to combine coordinates with population and capital information.
    
    Returns:
        None: Writes merged data to 'countries_with_capital_population.csv'
    
    Files used:
        - countries_cleaned.csv: Output from clean_data()
        - Data/world_population.csv: Contains population and capital data
    
    Files created:
        - countries_with_capital_population.csv: Complete data with population and capitals
    """
    df = pd.read_csv("countries_cleaned.csv")
    df2 = pd.read_csv("Data/world_population.csv")
    
    df2 = df2.loc[:, ['Country/Territory', '2022 Population', 'Capital']]
    df2.rename(columns={'Country/Territory': 'COUNTRY', '2022 Population': 'POPULATION', 'Capital': 'CAPITAL'}, inplace=True)

    merged_df = pd.merge(df, df2[['COUNTRY', 'POPULATION', 'CAPITAL']], on=['COUNTRY'], how='inner') 
    
    return merged_df.to_csv("countries_with_capital_population.csv", index=False)

def difficulty_levels():
    """Create three difficulty level datasets based on population.
    
    Reads the complete dataset and creates three CSV files with different numbers
    of countries, sorted by population (most populous first):
    - Easy: Top 50 most populous countries
    - Medium: Top 120 most populous countries
    - Hard: All countries (193 UN members)
    
    Returns:
        tuple: (easy, medium, hard) - None values as files are written to disk
    
    Files used:
        - countries_with_capital_population.csv: Output from add_population_and_capitals()
    
    Files created:
        - Difficulties/easy_countries.csv: 50 most populous countries
        - Difficulties/medium_countries.csv: 120 most populous countries
        - Difficulties/hard_countries.csv: All 193 UN countries
    """
    df = pd.read_csv("countries_with_capital_population.csv")
    sorted_df = df.sort_values(by='POPULATION', ascending=False)
    
    easy = sorted_df.head(50).to_csv("Difficulties/easy_countries.csv", index=False)
    medium = sorted_df.head(120).to_csv("Difficulties/medium_countries.csv", index=False)
    hard = sorted_df.to_csv("Difficulties/hard_countries.csv", index=False)
    
    return easy, medium, hard

def clean_files():
    """Delete temporary CSV files created during data processing.
    
    Removes intermediate files that are no longer needed after creating
    the difficulty level datasets.
    
    Returns:
        bool: True if files were removed successfully, False if removal failed
    
    Files removed:
        - countries_cleaned.csv
        - countries_with_capital_population.csv
    """
    files_to_remove = ["countries_cleaned.csv", "countries_with_capital_population.csv"]
    for file in files_to_remove:
        if os.path.exists(file):
            os.remove(file)
    return True



if __name__ == "__main__":
    clean_data()
    add_population_and_capitals()
    difficulty_levels()
    clean_files()

