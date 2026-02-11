import streamlit as st
import pandas as pd
from controllers.connexion import logout
import plotly.express as px


def show():
    st.title(f"Bienvenue {st.session_state.username} 👋")


    df = st.session_state.deliveries.copy()

    nb_incidents = df["incident"].sum()
    nb_livreurs = df["driver_name"].nunique()
    nb_livraisonstotal = df["delivery_id"].count()
    nb_retards_ou_non_livres = df[
        (df["delivery_status"] != "livré") | (df["delay_minutes"] > 0)
    ].shape[0]

    col1, col2, col3 = st.columns(3)
    col1.metric("🚨 Incidents", nb_incidents)
    col2.metric("🚚 Livreurs", nb_livreurs)
    col3.metric("⏱️ Retards / Non livrés", nb_retards_ou_non_livres)


    #dashboard par livreur -----------

    driver_names = st.sidebar.selectbox('Sélectionnez un livreur', df['driver_name'].unique())
    nb_incidents_livreur = df[df['driver_name'] == driver_names]["incident"].sum()
    nb_incidents_indispo = df[(df['driver_name'] == driver_names) & (df['delivery_status'] == 'client_indisponible')]['delivery_status'].count()
    nb_incidents_fermee = df[(df['driver_name'] == driver_names) & (df['delivery_status'] == 'entreprise_fermee')]['delivery_status'].count()
    nb_incidents_retard = df[(df['driver_name'] == driver_names) & (df['delay_minutes'] > 0)]['delay_minutes'].count()
    nb_livraisons = df[df['driver_name'] == driver_names]["delivery_id"].count()
    total = nb_incidents_livreur / nb_livraisons * 100
    reussite = 100 - total
    incidentlivreurtotal = nb_incidents_livreur / nb_livraisonstotal * 100

    col1, col2, col3,col4,col5,col6, col7 = st.columns(7)
    col1.metric("🚨 client indispo", nb_incidents_indispo)
    col2.metric("🚨 Incidents", nb_incidents_livreur)
    col3.metric("🚨 Entreprise fermée", nb_incidents_fermee)
    col4.metric("🚨 retard livraison", nb_incidents_retard)
    col5.metric("nombre de livraison", nb_livraisons)
    col6.metric("Pourcentage reussite", reussite, "%")
    col7.metric("impact total du livreur", incidentlivreurtotal, "%")


# ===== Fromages
    st.subheader("📊 Répartition des incidents par type")


    fromage_data = {
    "Type d'incident": ["Client indispo", "Entreprise fermée", "Retard livraison"],
    "Nombre": [nb_incidents_indispo, nb_incidents_fermee, nb_incidents_retard]
    }
    df_fromage = pd.DataFrame(fromage_data)

    fig_fromage = px.pie(df_fromage, names="Type d'incident", values="Nombre",
                     title=f"Répartition des incidents pour {driver_names}",
                     color_discrete_sequence=px.colors.sequential.RdBu)
    st.plotly_chart(fig_fromage, use_container_width=True)

    st.subheader(f"📊 Impact du livreur {driver_names}")

    impact_livreur = nb_incidents_livreur / nb_livraisonstotal * 100

    df_impact = pd.DataFrame({"Livreur": [driver_names], "Impact (%)": [impact_livreur]})

# bar chart simple
    st.bar_chart(df_impact.set_index("Livreur")["Impact (%)"])

#____________________________________________________________
    df_filtered = df[df['driver_name'] == driver_names]
    st.write(f"Données pour : {driver_names}", df_filtered)
    st.subheader("📊 Impact global des livreurs")

# impact par livreur = nb incidents / total livraisons
    impact_data = {driver: df[df['driver_name']==driver]['incident'].sum() / nb_livraisonstotal * 100 
               for driver in df['driver_name'].unique()}


    df_impact = pd.DataFrame(list(impact_data.items()), columns=["Livreur", "Impact (%)"])

    st.bar_chart(df_impact.set_index("Livreur")["Impact (%)"])



    st.divider()

    st.subheader("📦 Détail des livraisons")
    st.dataframe(df, use_container_width=True)

    st.divider()

    if st.button("Se déconnecter"):
        logout()
