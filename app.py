import streamlit as st
from emoji_dict import emoji_map
import base64

# ---------- Background Function ----------
def set_background(image_file):
    with open(image_file, "rb") as f:
        encoded_string = base64.b64encode(f.read()).decode()
    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: url("data:image/png;base64,{encoded_string}");
            background-size: cover;
            background-repeat: no-repeat;
            background-attachment: fixed;
        }}
        /* Style for the ENTER TEXT label */
        .custom-label {{
            font-size: 22px;
            font-weight: bold;
            color: black; /* Changed to black */
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

# ---------- Page Config ----------
st.set_page_config(page_title="Emoji Translator", page_icon="😊")

# ---------- Set Background ----------
set_background("bg1.jpg")  # Change to your background file

# ---------- App Title ----------
st.title("✨ Emoji Translator")
st.write("Type a sentence, and I’ll replace words with emojis where possible!")

# ---------- Bold Custom Input Label ----------
st.markdown('<p class="custom-label">ENTER TEXT:</p>', unsafe_allow_html=True)
user_text = st.text_area("", height=150)  # Empty label to use custom one

# ---------- Translate Function ----------
def translate_to_emoji(text):
    words = text.split()
    translated_words = []
    for word in words:
        clean_word = word.lower().strip(".,!?")
        if clean_word in emoji_map:
            translated_words.append(emoji_map[clean_word])
        else:
            translated_words.append(word)
    return " ".join(translated_words)

# ---------- Translate Button ----------
if st.button("Translate"):
    if user_text.strip() == "":
        st.warning("Please enter some text.")
    else:
        result = translate_to_emoji(user_text)
        st.subheader("Translation:")
        st.write(result)
