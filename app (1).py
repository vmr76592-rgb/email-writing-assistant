
import streamlit as st
from deep_translator import GoogleTranslator

st.set_page_config(
    page_title="Email Writing Assistant",
    page_icon="📧"
)

st.title("📧 Email Writing Assistant")
st.write("Generate and improve emails easily.")

tone = st.selectbox(
    "Tone",
    ["Professional", "Friendly", "Formal"]
)

purpose = st.text_input(
    "Purpose",
    placeholder="Example: Request leave for 2 days"
)

recipient = st.text_input(
    "Recipient",
    placeholder="Example: HR"
)


def generate_email(tone, purpose, recipient):

    if tone == "Professional":
        greeting = f"Dear {recipient},"
        closing = "Best regards,\nYour Name"

    elif tone == "Friendly":
        greeting = f"Hello {recipient},"
        closing = "Thanks,\nYour Name"

    else:
        greeting = f"Dear {recipient},"
        closing = "Sincerely,\nYour Name"

    return f"""Subject: {purpose.title()}

{greeting}

I hope you are doing well.

I am writing regarding {purpose.lower()}.

I kindly request you to consider my request.

Thank you for your time and consideration.

{closing}
"""


if "email" not in st.session_state:
    st.session_state.email = ""


if st.button("✉️ Generate Email"):

    if purpose and recipient:

        st.session_state.email = generate_email(
            tone,
            purpose,
            recipient
        )

    else:
        st.warning("Please enter Purpose and Recipient.")


if st.session_state.email:

    st.subheader("Generated Email")

    st.session_state.email = st.text_area(
        "Email",
        st.session_state.email,
        height=300
    )

    col1, col2 = st.columns(2)

    with col1:

        if st.button("✏️ Rewrite"):

            st.session_state.email = (
                st.session_state.email.replace(
                    "I am writing regarding",
                    "I would like to formally contact you regarding"
                )
            )

            st.rerun()

    with col2:

        if st.button("✂️ Shorten"):

            st.session_state.email = (
                st.session_state.email.replace(
                    "I hope you are doing well.\n\n",
                    ""
                )
            )

            st.rerun()


    if st.button("✅ Improve Grammar"):

        st.session_state.email = (
            st.session_state.email.replace(
                "I am writing regarding",
                "I am writing to request"
            )
        )

        st.rerun()


    language = st.selectbox(
        "Translate to",
        ["Kannada", "Hindi", "Tamil", "Telugu", "English"]
    )

    if st.button("🌐 Translate"):

        languages = {
            "Kannada": "kn",
            "Hindi": "hi",
            "Tamil": "ta",
            "Telugu": "te",
            "English": "en"
        }

        try:

            st.session_state.email = GoogleTranslator(
                source="auto",
                target=languages[language]
            ).translate(st.session_state.email)

            st.rerun()

        except Exception as e:

            st.error(f"Translation error: {e}")
