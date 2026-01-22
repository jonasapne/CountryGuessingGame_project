"""
Tests for change_dataset module to verify data processing and cleaning.

moduleauthor: Jonas Apneseth
"""

import pytest
import change_dataset as cd
import pandas as pd
import os


class TestChangeDataset:
    """Test suite for change_dataset data processing functions."""

    def test_clean_data_columns(self):
        """Test clean_data creates correct columns."""
        cd.clean_data()
        
        df = pd.read_csv("countries_cleaned.csv")
        expected_columns = ['ID', 'COUNTRY', 'LONGITUDE', 'LATITUDE']
        
        assert list(df.columns) == expected_columns

    def test_add_population_and_capitals_columns(self):
        """Test add_population_and_capitals creates correct columns."""
        cd.clean_data()
        cd.add_population_and_capitals()
        
        df = pd.read_csv("countries_with_capital_population.csv")
        expected_columns = ['ID', 'COUNTRY', 'LONGITUDE', 'LATITUDE', 'POPULATION', 'CAPITAL']
        
        assert list(df.columns) == expected_columns

    def test_difficulty_levels_columns(self):
        """Test difficulty_levels creates files with correct columns."""
        cd.clean_data()
        cd.add_population_and_capitals()
        cd.difficulty_levels()
        
        easy_df = pd.read_csv("Difficulties/easy_countries.csv")
        medium_df = pd.read_csv("Difficulties/medium_countries.csv")
        hard_df = pd.read_csv("Difficulties/hard_countries.csv")
        
        expected_columns = ['ID', 'COUNTRY', 'LONGITUDE', 'LATITUDE', 'POPULATION', 'CAPITAL']
        
        assert list(easy_df.columns) == expected_columns
        assert list(medium_df.columns) == expected_columns
        assert list(hard_df.columns) == expected_columns 
    def test_difficulty_levels_row_counts(self):
        """Test difficulty_levels creates correct number of rows."""
        cd.clean_data()
        cd.add_population_and_capitals()
        cd.difficulty_levels()

        easy_df = pd.read_csv("Difficulties/easy_countries.csv")
        medium_df = pd.read_csv("Difficulties/medium_countries.csv")
        hard_df = pd.read_csv("Difficulties/hard_countries.csv")

        assert len(easy_df) == 50
        assert len(medium_df) == 120
        assert len(hard_df) == 193

    def test_difficulty_levels_sorted_by_population(self):
        """Test difficulty_levels are sorted by population (descending)."""
        cd.clean_data()
        cd.add_population_and_capitals()
        cd.difficulty_levels()

        df = pd.read_csv("Difficulties/easy_countries.csv")
        assert df['POPULATION'].is_monotonic_decreasing

    def test_clean_files_removes_temporary_files(self):
        """Test clean_files removes all temporary CSV files."""
        # Create all files first
        cd.clean_data()
        cd.add_population_and_capitals()
        cd.difficulty_levels()
        
        # Verify files exist before cleanup
        assert os.path.exists("countries_cleaned.csv")
        assert os.path.exists("countries_with_capital_population.csv")
        
        # Run cleanup
        result = cd.clean_files()
        
        # Verify cleanup was successful
        assert result is True
        assert not os.path.exists("countries_cleaned.csv")
        assert not os.path.exists("countries_with_capital_population.csv")

if __name__ == "__main__":
    pytest.main()