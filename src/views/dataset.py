import streamlit as st
import pandas as pd

def load_view():
    st.title("Jeu de données")

    # Charger les données
    df = pd.read_csv("data/routes_performance.csv", sep=";")
    
    st.write("Voici un aperçu des données utilisées pour l'analyse des tournées de livraison :")
    st.dataframe(df.head(10))
    
    st.write("### Description des colonnes principales :")
    st.markdown("""
    - **Stop ID** : Identifiant unique de chaque arrêt.
    - **Address ID** : Identifiant de l’adresse de l’arrêt.
    - **Week ID** : Numéro de la semaine (plusieurs semaines dans le jeu de données).
    - **Country** : Code pays.
    - **Day of Week** : Jour de la semaine (Monday, Tuesday...).
    - **IndexP** : Ordre prévu de l’arrêt dans la tournée.
    - **IndexA** : Ordre réel de l’arrêt dans la tournée.
    - **Arrived Time** : Heure d’arrivée réelle (en secondes).
    - **Earliest Time** et **Latest Time** : Fenêtre horaire prévue pour la livraison.
    - **DistanceP** et **DistanceA** : Distance prévue et distance réellement parcourue (en km).
    - **Depot** : 1 si l’arrêt est un dépôt (point de départ/retour), 0 sinon.
    - **Delivery** : 1 si c’est une livraison, 0 sinon.
    """)

    st.write(f"Le jeu contient {df.shape[0]} lignes (arrêts) et {df.shape[1]} colonnes.")

