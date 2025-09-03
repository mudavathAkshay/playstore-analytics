import streamlit as st
import pandas as pd

apps = pd.read_csv("data/googleplaystore_cleaned.csv")

st.title("Google Play Store Dashboard")
cat = st.selectbox("Select Category", ['All'] + list(apps['Category'].dropna().unique()))
rating = st.slider("Minimum Rating", 1.0, 5.0, 4.0)

df = apps.copy()
if cat != 'All':
    df = df[df['Category']==cat]
df = df[df['Rating']>=rating]

st.metric("Number of Apps", len(df))
st.dataframe(df[['App','Rating','Installs','Price']].sort_values('Installs', ascending=False).head(20))