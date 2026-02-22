import streamlit as st

def show():

    st.title("Analyse des livraisons")

    st.subheader(" Constats")

    st.write("""
    - Une part importante des incidents provient de clients indisponibles  
    - Les retards ont un impact direct sur la réussite des livraisons  
    - Des écarts de performance existent entre les livreurs  
    - Le livreur 1 représente environ 14% des incidents totaux, ce qui en fait le plus impactant
    """)

    st.subheader("Recommandations")

    st.write("""
    - Accompagner les livreurs les plus impactants pour améliorer leurs performances  
    - Optimiser les tournées pour limiter les retards  
    - Mettre en place un suivi régulier des performances  
    """)

    st.subheader(" Conclusion")

    st.write("""
    Ce dashboard permet d’identifier rapidement les causes principales d’échec.  
    Il aide à la prise de décision pour améliorer la qualité du service de livraison  
    et orienter les décisions managériales.
    """)
