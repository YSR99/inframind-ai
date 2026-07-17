import streamlit as st
from api import upload_document, ask_question

st.set_page_config(
    page_title="InfraMind AI",
    layout="wide",
    initial_sidebar_state="collapsed"
)

left, center, right = st.columns([1, 2.8, 1])

with center:

    col1, col2 = st.columns([3, 2])

    with col1:
        st.markdown("## InfraMind AI")

    with col2:
        st.caption("Intelligent Document Copilot")

    st.divider()

    # ---------------- Document ---------------- #

    st.subheader("Document")

    uploaded_file = st.file_uploader(
        "Choose a PDF",
        type=["pdf"],
        label_visibility="collapsed"
    )

    upload_btn = st.button(
        "Upload Document",
        use_container_width=True
    )

    if upload_btn:

        if uploaded_file is None:
            st.warning("Please choose a PDF first.")

        else:
            try:
                with st.spinner("Indexing document..."):
                    result = upload_document(uploaded_file)

                st.success(
                    f"Document indexed successfully."
                )

            except Exception as e:
                st.error(f"Upload failed: {e}")

    st.divider()

    # ---------------- Question ---------------- #

    st.subheader("Question")

    question = st.text_input(
        "",
        placeholder="Ask something about your document...",
        label_visibility="collapsed"
    )

    ask_btn = st.button(
        "Ask ",
        use_container_width=True
    )

    st.divider()

    # ---------------- Answer ---------------- #

    st.subheader("Answer")

    answer_container = st.container(border=True)

    # ---------------- Sources ---------------- #

    st.subheader("Sources")

    source_container = st.container(border=True)

    if ask_btn:

        if not question.strip():
            st.warning("Question cannot be empty.")

        else:

            try:

                with st.spinner("Generating answer..."):
                    result = ask_question(question)

                with answer_container:
                    st.write(result["answer"])

                with source_container:

                    if result["sources"]:

                        for source in result["sources"]:
                            st.write(
                                f"• {source['document']} (Page {source['page']})"
                            )

                    else:
                        st.write("No sources found.")

            except Exception as e:
                st.error(f"Error: {e}")

    else:

        with answer_container:
            st.write("Your answer will appear here.")

        with source_container:
            st.write("No sources available.")