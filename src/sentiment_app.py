import streamlit as st
from textblob import TextBlob

# Configuration de la page
st.set_page_config(page_title="Analyseur de Sentiments", layout="centered")

# Titre principal
st.title("🎯 Analyseur de Sentiments")
st.write("Entrez un texte pour analyser le sentiment (Positif, Négatif ou Neutre)")

# Séparateur
st.divider()

# Zone de saisie de texte
text_input = st.text_area("📝 Entrez votre texte ici:", placeholder="Exemple: Je suis très heureux aujourd'hui!", height=150)

# Bouton d'analyse
if st.button("Analyser le sentiment", type="primary"):
    if text_input.strip():
        # Analyse avec TextBlob
        blob = TextBlob(text_input)
        polarity = blob.sentiment.polarity
        subjectivity = blob.sentiment.subjectivity
        
        # Détermination du sentiment
        if polarity > 0.1:
            sentiment = "😊 Positif"
            color = "green"
        elif polarity < -0.1:
            sentiment = "😞 Négatif"
            color = "red"
        else:
            sentiment = "😐 Neutre"
            color = "gray"
        
        # Affichage des résultats
        st.divider()
        st.subheader("📊 Résultats de l'analyse")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.metric("Sentiment", sentiment)
        
        with col2:
            st.metric("Score de Polarité", f"{polarity:.2f}")
        
        st.metric("Subjectivité", f"{subjectivity:.2f}")
        
        # Barre de progression
        st.divider()
        st.subheader("📈 Détails de l'analyse")
        
        if polarity > 0.1:
            st.success(f"✅ Le texte est **POSITIF** (score: {polarity:.2f})")
        elif polarity < -0.1:
            st.error(f"❌ Le texte est **NÉGATIF** (score: {polarity:.2f})")
        else:
            st.info(f"⚠️ Le texte est **NEUTRE** (score: {polarity:.2f})")
        
        # Explication
        st.write(f"**Subjectivité:** {subjectivity:.2f} (0=objectif, 1=subjectif)")
        
    else:
        st.warning("⚠️ Veuillez entrer un texte avant d'analyser!")

# Pied de page
st.divider()
st.info("💡 Tip: La polarité varie de -1 (très négatif) à +1 (très positif)")


# streamlit run sentiment_app.py
# streamlit run sentiment_app.py
# python -m streamlit run sentiment_app.py
