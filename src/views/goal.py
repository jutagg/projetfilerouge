import streamlit as st
import pandas as pd
from datetime import datetime
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt



player = 'Roger Federer'
df = pd.read_csv('https://github.com/ipython-books/'
                 'cookbook-2nd-data/blob/master/'
                 'federer.csv?raw=true',
                 parse_dates=['start date'],
                 dayfirst=True)

def load_view():    
    st.write("""
    Ce projet a pour but d'analyser un jeu de données de tournées de livraison afin d'optimiser les trajets et les performances.
    
    Les objectifs principaux sont :
    - Comprendre le déroulement des tournées de livraison à partir des données brutes.
    - Identifier les écarts entre les trajets prévus et réalisés.
    - Analyser les retards et leurs causes possibles.
    - Proposer des pistes d'amélioration pour optimiser la logistique.
    
    Cette analyse permettra d'améliorer la gestion des tournées et la satisfaction client.
    """)

    st.write("### Pourquoi ce projet est important")
    st.write("""
    Dans le secteur de la logistique, optimiser les tournées réduit les coûts, améliore la ponctualité et limite l'empreinte carbone.
    Ce projet peut aider à mieux planifier les livraisons et à identifier les points faibles du système actuel.
    """)

