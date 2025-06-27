import streamlit as st
from src.router import redirect
def load_view():

 st.title("Page d'accueil")
 st.header("Analyse des tournées de livraison")
 st.markdown("""
Ce projet a pour objectif d’analyser la performance des tournées de livraison sur plusieurs semaines.

À partir du jeu de données fourni, nous avons étudié :

Le taux de livraisons réalisées dans les temps, par jour de la semaine, par semaine, par pays et par chauffeur,

L’identification des meilleurs et pires chauffeurs en termes de respect des délais,

Les routes posant le plus de problèmes avec un focus sur celles ayant 100% de retards,

L’analyse des retards cumulés par chauffeur sur ces routes critiques.

Cette analyse s’inscrit dans une démarche de Data Science complète :

Définition claire des indicateurs clés (livraison à temps, retards),

Exploration et nettoyage du jeu de données,

Agrégation et calcul des taux de service,

Visualisation des résultats pour faciliter la prise de décision,

Mise en avant des pistes d’amélioration pour optimiser les tournées et le suivi opérationnel.
    """)