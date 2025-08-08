# cleaning.py

import pandas as pd
import numpy as np
import re

# Dictionary of top 10 intelligent breeds
intelligence_ranks = {
    'Border Collie': 1,
    'Poodle': 2,
    'German Shepherd Dogs': 3,
    'Retrievers (Golden)': 4,
    'Doberman Pinscher': 5,
    'Shetland Sheepdog': 6,
    'Retrievers (Labrador)': 7,
    'Papillon': 8,
    'Rottweiler': 9,
    'Australian Cattle Dog': 10
}

# Clean individual breed name
def clean_breed_name(breed):
    if isinstance(breed, str):
        breed = breed.lower()
        breed = breed.strip()
        breed = re.sub(r'\xa0', ' ', breed)  # remove non-breaking spaces
        breed = re.sub(r's$', '', breed)  # remove plurals (basic)
        breed = re.sub(r'[^a-zA-Z ()]', '', breed)
    return breed

# Clean full DataFrame and map intelligence ranks
def clean_breed_traits(df):
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_").str.replace("(", "").str.replace(")", "")
    
    if 'breed' in df.columns:
        df['breed_clean'] = df['breed'].apply(clean_breed_name)
        # Prepare mapping dictionary (also cleaned)
        cleaned_dict = {clean_breed_name(k): v for k, v in intelligence_ranks.items()}
        df['intelligence_rank'] = df['breed_clean'].map(cleaned_dict)

    # Convert units
    conversions = {
        'height_low_inches': 'height_low_cm',
        'height_high_inches': 'height_high_cm',
        'weight_low_lbs': 'weight_low_kg',
        'weight_high_lbs': 'weight_high_kg'
    }
    for inches_col, cm_col in conversions.items():
        if inches_col in df.columns:
            df[inches_col] = pd.to_numeric(df[inches_col], errors='coerce')
            factor = 2.54 if 'height' in inches_col else 0.453592
            df[cm_col] = df[inches_col] * factor

    return df

# Fill missing values in columns if present
def fill_missing_values(df):
    for col in ['reps_lower', 'reps_upper']:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce')
            df[col] = df[col].fillna(df[col].mean())
    return df
