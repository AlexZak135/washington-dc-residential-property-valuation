import pandas as pd

houses = pd.read_csv("data/raw/houses_raw.csv")

houses = houses.rename(columns = str.lower)

houses = houses.drop(columns = ["heat", "eyb", "sale_num", "style", "struct", 
                                "grade", "grade_d", "cndtn", "cndtn_d", 
                                "extwall", "roof", "intwall", 
                                "gis_last_mod_dttm", "objectid"])


# ------------------------------------------------------------------------------
raw = pd.read_csv("data/raw/houses_raw.csv")
raw = raw.rename(columns = str.lower)
raw = raw.drop(columns = ["heat", "eyb", "sale_num", "style", "struct", "grade",
                          "grade_d", "cndtn", "cndtn_d", "extwall", "roof", 
                          "intwall", "gis_last_mod_dttm", "objectid"])