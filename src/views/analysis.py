import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from plotly.subplots import make_subplots
import plotly.graph_objects as go

def load_view():
    st.title("Analyse des tournées de livraison 📦")

    # Chargement des données
    try:
        df = pd.read_csv("data/routes_performance.csv", sep=";")
    except FileNotFoundError:
        st.error("Fichier 'routes_performance.csv' introuvable. Vérifiez le chemin.")
        return

    # Transformation des données
    df['en_retard'] = (df['Arrived Time'] > df['Latest Time']).astype(int)
    df['livree_dans_les_temps'] = ((df['Delivery'] == 1) & (df['en_retard'] == 0)).astype(int)

    # Menu interactif
    menu = st.sidebar.radio(
        "Navigation",
        [
            "Vue générale",
            "Taux de livraison par jour",
            "Meilleurs et pires chauffeurs",
            "Détails par chauffeur",
            "Évolution hebdomadaire",
            "Routes 100% en retard"
        ]
    )

    # Vue générale
    if menu == "Vue générale":
        st.header("Vue générale des performances 🚛")

        # Données globales
        total_livraisons = len(df)
        livraisons_reussies = df['livree_dans_les_temps'].sum()
        livraisons_ratees = total_livraisons - livraisons_reussies

        # Donut chart
        fig = make_subplots(specs=[[{"type": "domain"}]])
        fig.add_trace(
            go.Pie(
                labels=["Réussies", "En retard"],
                values=[livraisons_reussies, livraisons_ratees],
                hole=0.6,
                hoverinfo="label+percent+value",
                textinfo="label+percent"
            )
        )
        fig.update_traces(marker=dict(colors=["#32CD32", "#FF6347"]))
        fig.update_layout(title="Répartition des livraisons")

        st.plotly_chart(fig, use_container_width=True)

    # Taux de livraison par jour
    elif menu == "Taux de livraison par jour":
        st.header("Taux de livraisons dans les temps par jour de la semaine 📅")

        taux_jour = df.groupby('Day of Week')['livree_dans_les_temps'].mean() * 100
        fig, ax = plt.subplots()
        taux_jour.sort_index().plot(kind='bar', color='skyblue', ax=ax)
        ax.set_ylabel("Taux (%)")
        ax.set_ylim(0, 100)
        st.pyplot(fig)

    # Meilleurs et pires chauffeurs
    elif menu == "Meilleurs et pires chauffeurs":
        st.header("Classement des chauffeurs 🚗")

        taux_chauffeur = df.groupby('Driver ID')['livree_dans_les_temps'].mean() * 100

        # Top 5 meilleurs chauffeurs
        st.subheader("Top 5 meilleurs chauffeurs")
        top_5_meilleurs = taux_chauffeur.sort_values(ascending=False).head(5).reset_index()
        fig1, ax1 = plt.subplots()
        sns.barplot(data=top_5_meilleurs, x='Driver ID', y='livree_dans_les_temps', palette='Greens', ax=ax1)
        ax1.set_ylabel("Taux (%)")
        ax1.set_title("Top 5 meilleurs chauffeurs")
        st.pyplot(fig1)

        # Top 5 pires chauffeurs
        st.subheader("Top 5 pires chauffeurs")
        top_5_pires = taux_chauffeur.sort_values().head(5).reset_index()
        fig2, ax2 = plt.subplots()
        sns.barplot(data=top_5_pires, x='Driver ID', y='livree_dans_les_temps', palette='Reds', ax=ax2)
        ax2.set_ylabel("Taux (%)")
        ax2.set_title("Top 5 pires chauffeurs")
        st.pyplot(fig2)

    # Détails par chauffeur
    elif menu == "Détails par chauffeur":
        st.header("Détails d'un chauffeur spécifique 👩‍✈️")

        chauffeur_sel = st.selectbox("Choisissez un chauffeur :", options=df['Driver ID'].unique())
        if chauffeur_sel:
            df_chauffeur = df[df['Driver ID'] == chauffeur_sel]
            total = len(df_chauffeur)
            taux = df_chauffeur['livree_dans_les_temps'].mean() * 100

            st.metric("Total de livraisons", total)
            st.metric("Taux de livraisons à temps", f"{taux:.2f}%")
            st.dataframe(df_chauffeur)

    # Évolution hebdomadaire
    elif menu == "Évolution hebdomadaire":
        st.header("Évolution hebdomadaire des performances 📈")

        taux_par_semaine = df.groupby('Week ID')['livree_dans_les_temps'].mean() * 100
        fig, ax = plt.subplots()
        taux_par_semaine.plot(kind='line', marker='o', color='purple', ax=ax)
        ax.set_ylabel("Taux (%)")
        ax.set_ylim(0, 100)
        ax.set_title("Évolution du taux de livraisons dans les temps")
        st.pyplot(fig)

    # Routes 100% en retard
    elif menu == "Routes 100% en retard":
        st.header("Routes avec 100% de retard 🚧")

        agg = df.groupby('Route ID').agg(
            total_points=('Stop ID', 'nunique'),
            retards=('en_retard', 'sum'),
            driver_id=('Driver ID', 'first')
        )
        agg['taux_retard'] = 100 * agg['retards'] / agg['total_points']
        routes_100 = agg[agg['taux_retard'] == 100].sort_values(by='total_points', ascending=False)

        st.dataframe(routes_100)

        # Détails route sélectionnée
        route_sel = st.selectbox("Choisissez une route :", options=routes_100.index)
        if route_sel:
            df_route = df[df['Route ID'] == route_sel]
            st.dataframe(df_route)

