import streamlit as st
import pandas as pd
from controllers.connexion import logout
import plotly.express as px


def show():
    st.title(f"Bienvenue {st.session_state.username} ")

    df = st.session_state.deliveries.copy()

    df["delivery_date"] = pd.to_datetime(df["delivery_date"])

    nb_incidents = df["incident"].sum()
    nb_indispo = df[df['delivery_status']=='client_indisponible'].shape[0]
    nb_ferme = df[df['delivery_status']=='entreprise_fermee'].shape[0]
    nb_retard = df[df['delay_minutes']>0].shape[0]

    nb_livreurs = df["driver_name"].nunique()
    nb_livraisons = df["delivery_id"].count()

    reussite = 100 - (nb_incidents / nb_livraisons * 100)

    st.subheader("Indicateurs globaux")

    c1, c2 = st.columns(2)

    with c1:
        st.metric("Clients indispo", nb_indispo)
        st.metric("Entreprises fermées", nb_ferme)
        st.metric("Livraisons", nb_livraisons)

    with c2:
        st.metric("Retards", nb_retard)
        st.metric("Livreurs", nb_livreurs)
        st.metric("Réussite %", f"{reussite:.1f}%")

    st.divider()

    st.subheader("Analyses")

    fromage_data = {
        "Type": ["Client indispo","Entreprise fermée","Retard"],
        "Nombre": [nb_indispo, nb_ferme, nb_retard]
    }

    df_fromage = pd.DataFrame(fromage_data)

    fig_pie = px.pie(df_fromage, names="Type", values="Nombre")

    impact_driver = df.groupby("driver_name")["incident"].sum()

    g1, g2 = st.columns(2)

    with g1:
        st.plotly_chart(fig_pie, use_container_width=True)

    with g2:
        st.bar_chart(impact_driver)

    st.divider()

    st.subheader(" Impact des livreurs par jour")

    impact_day = df.groupby(
        [df["delivery_date"].dt.date, "driver_name"]
    )["incident"].sum().reset_index()

    fig = px.bar(
        impact_day,
        x="delivery_date",
        y="incident",
        color="driver_name",
        barmode="group"
    )

    st.plotly_chart(fig, use_container_width=True)

    # -------- PERFORMANCE --------
    st.subheader(" Performance des livreurs")

    df["success"] = (
        (df["delivery_status"]=="livré") &
        (df["delay_minutes"]==0)
    ).astype(int)

    perf = df.groupby(
        [df["delivery_date"].dt.date, "driver_name"]
    )["success"].mean().reset_index()

    fig = px.line(perf,
                  x="delivery_date",
                  y="success",
                  color="driver_name",
                  markers=True)

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    st.subheader("Détail des livraisons")
    st.dataframe(df, use_container_width=True)
