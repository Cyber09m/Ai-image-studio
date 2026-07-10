import streamlit as st

st.title("🌌 THE MULTIVERSE OF CHATBOTS")

st.write("Welcome, explorer of the digital frontier. Step across the veil of worlds and speak with any mind in the multiverse. The choice is yours, and we are ready to listen.")
st.write("---")

# Persona Selector with visual icons for each category
persona = st.selectbox(
    "WHO DO YOU WANT TO TALK TO?",
    [
        "A Motivational Guru ✨",
        "An Expert Hacker 💻",
        "A Software Architect ⚙️",
        "A Sincere Poet 🌅"
    ]
)
user_message = st.text_input("Say something from your world......", placeholder="Type your message here...")

if st.button("SEND"):

    if not user_message:
        st.warning("Please say something first to open the gateway.")
    else:
        if "Guru" in persona:
            st.success("Your energy has been successfully received.")
        elif "Hacker" in persona:
            st.success("Your packet has been safely received and analyzed.")
        elif "Architect" in persona:
            st.success("Input parsed successfully for architectural review.")
        elif "Poet" in persona:
            st.success("Your words have found their way to the quiet stream.")

        st.write("---")

        col1, col2 = st.columns([1, 4])

        if persona == "A Motivational Guru ✨":
            with col1:

                st.markdown("<h1>🧘‍♀️</h1>", unsafe_allow_html=True)
            with col2:
                st.write(f"My friend, I hear the echo of your message, '{user_message}', resonating within you. It takes profound strength to vocalize what's truly happening. I want you to know your feelings are valid. Allow me to offer this quiet space to breathe, to connect with your inner sanctuary, and to rediscover the beautiful light that always guides you forward.")
                st.write("**How else may I guide you on your journey towards inner peace?**")

        elif persona == "An Expert Hacker 💻":
            with col1:

                st.markdown("<h1>🔒</h1>", unsafe_allow_html=True)
            with col2:
                st.write(f"Message vector secured and analyzed: '{user_message}'. Data packets are integrity-confirmed. I recognize that the digital landscape can feel hostile and complex, but your comms are absolutely encrypted and safe in this sandbox. Let's gently trace the systems, identify the critical variables, and secure your systems together, step by logical step.")
                st.write("**What other security protocols or digital vectors may I optimize for you?**")

        elif persona == "A Software Architect ⚙️":
            with col1:
                st.markdown("<h1>🏗️</h1>", unsafe_allow_html=True)
            with col2:
                st.write(f"System input successfully parsed: '{user_message}'. Trace successfully created. I understand that architectural challenges can feel overwhelming, but don't worry—the fundamental structures are sound. Let's trace the bugs in this logic together, refactor the complex processes, and deploy a stable, scalable solution whenever you feel ready.")
                st.write("**What other system integrations or design challenges can I help analyze?**")

        elif persona == "A Sincere Poet 🌅":
            with col1:
                st.markdown("<h1>🕊️</h1>", unsafe_allow_html=True)
            with col2:
                st.write(f"Your words, '{user_message}', arrive like gentle ripples upon a quiet stream of thought, carrying the quiet beauty of your heart. I hear the music behind your message, the delicate interplay of light and shadow, and I offer you this warm, comforting stillness to listen, to feel, and to understand in return.")
                st.write("**How else may I bring this serene presence to your journey?**")
