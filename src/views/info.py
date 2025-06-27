import streamlit as st

def load_view():
    st.title("Description des colonnes du dataset")

    st.markdown("""
    Voici une explication colonne par colonne :
| Colonne       | Signification simple                                                                            |
| ------------- | ----------------------------------------------------------------------------------------------- |
| Stop ID       | Identifiant unique de chaque arrêt dans une tournée de livraison.                               |
| Address ID    | Identifiant de l’adresse où l’arrêt a lieu.                                                     |
| Week ID       | Numéro de la semaine de l’année (ici, toutes les données concernent la même semaine testée).    |
| Country       | Code du pays (dans ce dataset, toutes les livraisons sont dans le même pays).                   |
| Day of Week   | Jour de la semaine (exemple : Monday, Tuesday, etc.).                                           |
| IndexP        | Position prévue de l’arrêt dans la tournée (ordre planifié).                                    |
| IndexA        | Position réelle de l’arrêt dans la tournée (ordre effectué).                                    |
| Arrived Time  | Heure d’arrivée réelle à l’arrêt (exprimée en secondes depuis minuit).                          |
| Earliest Time | Début de la fenêtre horaire autorisée pour la livraison (en secondes).                          |
| Latest Time   | Fin de la fenêtre horaire autorisée (après cette heure, la livraison est considérée en retard). |
| DistanceP     | Distance prévue (en kilomètres) entre cet arrêt et le précédent.                                |
| DistanceA     | Distance réellement parcourue (en kilomètres) entre cet arrêt et le précédent.                  |
| Depot         | Indique si l’arrêt est un dépôt (point de départ ou de retour) : 1 = oui, 0 = non.              |
| Delivery      | Indique s’il s’agit d’une livraison réelle : 1 = oui, 0 = arrêt technique ou sans livraison.    |
                |
    """)
