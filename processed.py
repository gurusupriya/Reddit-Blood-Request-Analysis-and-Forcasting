from scrap import scrape_blood_alerts
import pandas as pd
from sklearn.preprocessing import LabelEncoder

def processing():
    df = scrape_blood_alerts()
    df['date'] = pd.to_datetime(df['date'])
    df = df.sort_values(by='date', ascending=False)
    df["year"] = df["date"].dt.year
    le = LabelEncoder()
    df['region_encoded'] = le.fit_transform(df['region'])
    return df


