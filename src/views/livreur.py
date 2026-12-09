import streamlit as st
import pandas as pd
import plotly.express as px

def show():

    st.title(f"Suivi de performance")

    df = st.session_state.deliveries.copy()

    df["delivery_date"] = pd.to_datetime(df["delivery_date"])

    nb_livraisonstotal = df["delivery_id"].count()

    driver_names = st.sidebar.selectbox(
        "Sélectionnez un livreur",
        df["driver_name"].unique()
    )

    df_driver = df[df["driver_name"] == driver_names]

    nb_incidents_livreur = df_driver["incident"].sum()
    nb_incidents_indispo = df_driver[df_driver["delivery_status"]=="client_indisponible"].shape[0]
    nb_incidents_fermee = df_driver[df_driver["delivery_status"]=="entreprise_fermee"].shape[0]
    nb_incidents_retard = df_driver[df_driver["delay_minutes"]>0].shape[0]
    nb_livraisons = df_driver["delivery_id"].count()

    reussite = 100 - (nb_incidents_livreur / nb_livraisons * 100)
    impact_total = (nb_incidents_livreur / nb_livraisonstotal * 100)

    st.subheader("Indicateurs")

    c1, c2 = st.columns(2)

    with c1:
        st.metric("Clients indispo", nb_incidents_indispo)
        st.metric("Entreprises fermées", nb_incidents_fermee)
        st.metric("Livraisons", nb_livraisons)

    with c2:
        st.metric("Retards", nb_incidents_retard)
        st.metric("Réussite %", f"{reussite:.1f}%")
        st.metric("Impact global %", f"{impact_total:.1f}%")

    st.divider()

    st.subheader("📈 Analyses")

    fromage = pd.DataFrame({
        "Type": ["Client indispo","Entreprise fermée","Retard"],
        "Nombre": [nb_incidents_indispo, nb_incidents_fermee, nb_incidents_retard]
    })

    fig = px.pie(fromage, names="Type", values="Nombre")

    impact_day = df_driver.groupby("delivery_date")["incident"].sum()

    g1, g2 = st.columns(2)

    with g1:
        st.plotly_chart(fig, use_container_width=True)

    with g2:
        st.bar_chart(impact_day)

    fig = px.line(
    df_driver.groupby("delivery_date")["incident"].sum().reset_index(),
    x="delivery_date",
    y="incident",
    markers=True
)
    st.plotly_chart(fig, use_container_width=True)
    st.divider()

    st.subheader("Stats par date")

    date = st.date_input("Choisir une date")

    jour = df_driver[df_driver["delivery_date"].dt.date == date]

    st.write("Clients indisponibles :", (jour["delivery_status"]=="client_indisponible").sum())
    st.write("Entreprises fermées :", (jour["delivery_status"]=="entreprise_fermee").sum())
    st.write("Retards :", (jour["delay_minutes"]>0).sum())
    st.write("Total livraisons :", len(jour))

    st.divider()

    st.subheader("Détail des livraisons")
    st.dataframe(df_driver)
