"""
Test suite for solver module functions.

moduleauthor: Jonas Apneseth
"""

import solver as sv
import pytest

class TestSolver:
    def test_select_difficulty_easy(self, monkeypatch):
        "Test selecting easy difficulty"
        monkeypatch.setattr('builtins.input', lambda _: 'easy')
        assert sv.select_difficulty() == "Difficulties/easy_countries.csv"

    def test_select_difficulty_medium(self, monkeypatch):
        "Test selecting medium difficulty"
        monkeypatch.setattr('builtins.input', lambda _: 'medium')
        assert sv.select_difficulty() == "Difficulties/medium_countries.csv"

    def test_select_difficulty_hard(self, monkeypatch):
        "Test selecting hard difficulty"
        monkeypatch.setattr('builtins.input', lambda _: 'h')
        assert sv.select_difficulty() == "Difficulties/hard_countries.csv"

    def test_countries_df(self):
        "Test countries_df function for easy difficulty level"

        df = sv.countries_df("Difficulties/easy_countries.csv")
        assert len(df) == 50
        assert df[63] ==  ('Germany', 10.426171427430804, 51.08304539800482, 'Berlin', 83369843)
        assert df[108][0] == "Mexico"           
        assert df[35][3] == "Beijing"       

    def test_valid_guess_id(self):
        "Test various cases for valid_guess_id"

        df = sv.countries_df("Difficulties/easy_countries.csv")
        assert sv.valid_guess_id("Germany", df) == 63       #normal case
        assert sv.valid_guess_id("mexico", df) == 108       #case insensitive
        assert sv.valid_guess_id("  China  ", df) == 35     #leading/trailing spaces
        assert sv.valid_guess_id("Norway", df) is None      #not in dataset
        assert sv.valid_guess_id("", df) is None            #empty string

    def test_haversine(self):
        "Test haversine distance calculation between Germany and Mexico"

        df = sv.countries_df("Difficulties/easy_countries.csv")

        germany_coords = (df[63][1], df[63][2])  # Germany
        mexico_coords = (df[108][1], df[108][2])  # Mexico
        distance = sv.haversine(germany_coords[0], germany_coords[1], mexico_coords[0], mexico_coords[1])
        assert round(distance) == 9370

    def test_distance_to_answer(self):
        df = sv.countries_df("Difficulties/easy_countries.csv")
        distance = sv.distance_to_answer(df, 63, 108)  # Germany to Mexico
        assert round(distance) == 9370

    def test_calculate_bearing(self):
        "Test bearing from Germany to Mexico, Russia, Indonesia"

        df = sv.countries_df("Difficulties/easy_countries.csv")
        germany_coords = (df[63][1], df[63][2])  
        mexico_coords = (df[108][1], df[108][2])  
        russia_coords = (df[140][1], df[140][2])    
        indonesia_coords = (df[76][1], df[76][2])   

        # Germany to Mexico(GM), Russia(GR), Indonesia(GI)

        bearing_GM = sv.calculate_bearing(germany_coords[0], germany_coords[1], mexico_coords[0], mexico_coords[1])
        bearing_GR = sv.calculate_bearing(germany_coords[0], germany_coords[1], russia_coords[0], russia_coords[1])
        bearing_GI = sv.calculate_bearing(germany_coords[0], germany_coords[1], indonesia_coords[0], indonesia_coords[1])
        
        assert round(bearing_GM) == 302
        assert round(bearing_GR) == 44
        assert round(bearing_GI) == 79

    def test_direction_to_answer(self):
        "Test direction from Germany to Mexico, Russia, Indonesia"
        
        df = sv.countries_df("Difficulties/easy_countries.csv")
        direction_GM = sv.direction_to_answer(df, 63, 108)  # Germany to Mexico
        direction_GR = sv.direction_to_answer(df, 63, 140)   # Germany to Russia
        direction_GI = sv.direction_to_answer(df, 63, 76)   # Germany to Indonesia

        assert direction_GM == "NW ↖"
        assert direction_GR == "NE ↗"
        assert direction_GI == "E →"

    def test_get_capital(self):
        "Test capitals for Germany (63) and Mexico (108)"
        
        df = sv.countries_df("Difficulties/easy_countries.csv")

        assert sv.get_capital(63, df) == "Berlin"           
        assert sv.get_capital(108, df) == "Mexico City"     
        assert sv.get_capital(999, df) is None

    def test_validate_capital_guess(self):
        "Test various cases for capital validation for Germany (63) and Mexico (108)"

        df = sv.countries_df("Difficulties/easy_countries.csv")

        assert sv.validate_capital_guess(63, "Berlin", df) is True         
        assert sv.validate_capital_guess(63, "berlin", df) is True         
        assert sv.validate_capital_guess(63, "  Berlin  ", df) is True     
        assert sv.validate_capital_guess(63, "Munich", df) is False        
        assert sv.validate_capital_guess(108, "Mexico City", df) is True   

    def test_common_spelling_mistakes(self):
        "Test common spelling mistakes"

        assert sv.common_spelling_mistakes("US") == "united states"
        assert sv.common_spelling_mistakes("DRC") == "congo drc"
        assert sv.common_spelling_mistakes("France") == "france"  # No correction, just lowercase

    def test_list_countries_matrix(self):
        "Test listing countries in matrix format"

        df = sv.countries_df("Difficulties/easy_countries.csv")
        output = sv.list_countries_matrix(df)
        output_lines = output.split("\n")

        assert len(output_lines) > 0
        assert "Afghanistan" in output_lines[0]
        assert "Yemen" in output_lines[-1]



if __name__ == "__main__":
    pytest.main()
    