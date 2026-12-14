import streamlit as st

st.set_page_config(
    page_title="Healthcare Assistant",
    page_icon="🏥"
)

st.title("🏥 AI Healthcare Document Assistant")

st.write(
    "Upload your medical document "
    "and ask questions about it."
)

uploaded_file = st.file_uploader(
    "Upload Medical PDF",
    type=["pdf"]
)

if uploaded_file:
    st.success("Document uploaded successfully!")

    question = st.text_input(
        "Ask a question about your document"
    )

    if st.button("Get Answer"):
        if question:
            st.info("Your question: " + question)
            st.write("Connect your LangChain RAG pipeline here.")