import streamlit as st
import time

# Page Setup (Bharata Style)
st.set_page_config(page_title="Bharata Radio Transmit", page_icon="📻")

st.title("📻 Bharata Super Radio Transfer")
st.subheader("Bina Laptop Wali Coding - Digital Don Style! 😎")

# 1. Microphone Input (Voice Feature)
st.write("### 🎤 Step 1: Voice Permission")
voice_on = st.checkbox("Allow Microphone to Transfer Voice")
if voice_on:
    st.success("Microphone Active: Ab aapki awaaz radio frequency mein convert hogi!")

# 2. Cable Detection Simulation
st.write("### 🔌 Step 2: Connect Phone Cable to Radio")
cable_status = st.toggle("Cable Connected?")

# 3. Transfer Action
if cable_status:
    st.info("Cable detected! Radio and Phone are now Best Friends (Like Gotia & Bharata).")
    
    filename = st.text_input("File ka naam likho (e.g. Song.mp3):", "Bhojpuri_Dhamaka.mp3")
    
    if st.button("🚀 Start High Pressure Transfer"):
        # Progress Bar for that cool look
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        for percent_complete in range(101):
            time.sleep(0.05) # Super fast transfer
            progress_bar.progress(percent_complete)
            status_text.text(f"Transferring: {percent_complete}%")
        
        st.balloons()
        st.success(f"✅ Message: {filename} Transfer Ho Gaya! Radio check karo Bharata bhai!")
        st.toast("Background Task: Running in sleep mode... 🌙")

else:
    st.warning("Pehle phone ki cable ko radio ke USB port mein lagao, tabhi 'High Pressure' kaam karega!")

# Gotia's Special Note
st.divider()
st.sidebar.title("Gotia's Advice 🧨")
st.sidebar.write(f"Oye **Bharata**, tera phone lag kar raha hai isliye maine code ekdam halka rakha hai.")
st.sidebar.write("Makan malik ko mat batana ki radio se signal chura rahe ho! 😂")
