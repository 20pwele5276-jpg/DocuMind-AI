
import os
import tempfile
import streamlit as st

from document_processor import process_document
from rag_pipeline import (
    create_vector_database,
    answer_question
)


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="DocuMind AI",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# SESSION STATE
# ==========================================

defaults = {
    "vector_database": None,
    "messages": [],
    "documents": []
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ==========================================
# CUSTOM DESIGN
# ==========================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

:root {
    color-scheme: light;
}

.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"] {
    background: #F5F7FC !important;
    color: #17233B !important;
    font-family: 'DM Sans', sans-serif !important;
}

.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

[data-testid="stMain"] h1,
[data-testid="stMain"] h2,
[data-testid="stMain"] h3 {
    color: #17233B !important;
    font-weight: 800 !important;
}

[data-testid="stMain"] p,
[data-testid="stMain"] label {
    color: #526078 !important;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background: #111827 !important;
}

[data-testid="stSidebar"] * {
    color: #F8FAFC !important;
}

/* HERO */

.hero {
    background: linear-gradient(120deg, #172554, #3730A3, #6D5CE8);
    padding: 38px;
    border-radius: 22px;
    margin-bottom: 25px;
}

.hero h1 {
    color: white !important;
    font-size: 36px;
}

.hero p {
    color: #E0E7FF !important;
}

.eyebrow {
    color: #C4B5FD !important;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2px;
}

/* METRIC CARDS */

.metric-card {
    background: white;
    border: 1px solid #E2E8F0;
    border-radius: 16px;
    padding: 22px;
}

.metric-label {
    color: #64748B !important;
    font-size: 12px;
    font-weight: 600;
}

.metric-value {
    color: #17233B !important;
    font-size: 27px;
    font-weight: 800;
    margin-top: 8px;
}

/* FEATURE CARDS */

.feature-card {
    background: white;
    border: 1px solid #E2E8F0;
    border-radius: 16px;
    padding: 22px;
    min-height: 140px;
}

.feature-icon {
    color: #635BDB !important;
    font-size: 25px;
}

.feature-title {
    color: #17233B !important;
    font-size: 16px;
    font-weight: 700;
}

.feature-description {
    color: #64748B !important;
    font-size: 13px;
    line-height: 1.6;
}

/* BUTTONS */

[data-testid="stMain"] .stButton button {
    background: #FFFFFF !important;
    color: #17233B !important;
    -webkit-text-fill-color: #17233B !important;
    border: 1px solid #D9DEEA !important;
    border-radius: 11px !important;
    font-weight: 600 !important;
    opacity: 1 !important;
}

[data-testid="stMain"] .stButton button:hover {
    background: #F0EEFF !important;
    color: #3730A3 !important;
    border-color: #635BDB !important;
}

/* UPLOADER */

[data-testid="stFileUploader"] {
    background: white !important;
    border: 1px dashed #A5A1ED !important;
    border-radius: 14px !important;
    padding: 12px !important;
}

[data-testid="stFileUploader"] * {
    color: #17233B !important;
}

/* CHAT */

[data-testid="stChatMessage"] {
    background: white !important;
    border: 1px solid #E2E8F0 !important;
    border-radius: 14px !important;
}

[data-testid="stChatMessage"] p {
    color: #26334D !important;
}

[data-testid="stChatInput"] {
    background: white !important;
}

[data-testid="stChatInput"] textarea {
    color: #17233B !important;
    -webkit-text-fill-color: #17233B !important;
}

/* DOCUMENT CARDS */

.document-card {
    background: white;
    border: 1px solid #E2E8F0;
    border-radius: 13px;
    padding: 17px;
    margin-bottom: 12px;
    color: #17233B !important;
}

hr {
    border-color: #E2E8F0 !important;
}

/* SIDEBAR STATUS MESSAGE */

[data-testid="stSidebar"] [data-testid="stAlert"] {
    background: #FFFFFF !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 12px !important;
}

[data-testid="stSidebar"] [data-testid="stAlert"] * {
    color: #17233B !important;
    -webkit-text-fill-color: #17233B !important;
    opacity: 1 !important;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown("""
    <div style="font-size:26px;font-weight:800;color:white">
        ✦ DocuMind <span style="color:#A78BFA">AI</span>
    </div>
    <div style="font-size:11px;letter-spacing:2px;color:#A5B4CC">
        DOCUMENT INTELLIGENCE
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### Navigation")

    page = st.radio(
        "Navigation",
        ["Workspace", "Document Library", "About"],
        label_visibility="collapsed"
    )

    st.markdown("---")
    st.markdown("### Your workspace")

    st.write(f"📄 Documents: {len(st.session_state.documents)}")

    if st.session_state.vector_database is not None:
        st.success("Knowledge engine ready")
    else:
        st.info("Waiting for documents")

    st.markdown("---")
    st.caption("DOCUMIND AI • VERSION 1.0")


# ==========================================
# WORKSPACE
# ==========================================

if page == "Workspace":

    st.markdown("""
    <div class="hero">
        <div class="eyebrow">YOUR PERSONAL KNOWLEDGE SPACE</div>
        <h1>Think beyond your documents.</h1>
        <p>
        Upload your files, explore their knowledge, and get
        intelligent answers grounded in your own information.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # DASHBOARD METRICS

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">UPLOADED DOCUMENTS</div>
            <div class="metric-value">
                {len(st.session_state.documents)}
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">CHAT MESSAGES</div>
            <div class="metric-value">
                {len(st.session_state.messages)}
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col3:

        engine_status = (
            "Active"
            if st.session_state.vector_database is not None
            else "Pending"
        )

        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">KNOWLEDGE ENGINE</div>
            <div class="metric-value">{engine_status}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    left, right = st.columns([1, 1.65], gap="large")

    # DOCUMENT UPLOAD

    with left:

        st.markdown("### Add knowledge")
        st.caption("Upload PDF, DOCX or TXT files.")

        uploaded_files = st.file_uploader(
            "Choose documents",
            type=["pdf", "docx", "txt"],
            accept_multiple_files=True
        )

        if st.button(
            "✦ Process documents",
            use_container_width=True
        ):

            if not uploaded_files:

                st.warning("Please select documents first.")

            else:

                all_chunks = []
                new_documents = []

                try:

                    progress = st.progress(0)

                    with st.spinner("Reading your documents..."):

                        for index, uploaded_file in enumerate(uploaded_files):

                            suffix = os.path.splitext(
                                uploaded_file.name
                            )[1]

                            with tempfile.NamedTemporaryFile(
                                delete=False,
                                suffix=suffix
                            ) as temp_file:

                                temp_file.write(
                                    uploaded_file.getvalue()
                                )

                                temp_path = temp_file.name

                            try:

                                chunks = process_document(temp_path)

                                for chunk in chunks:

                                    chunk["metadata"]["document_name"] = (
                                        uploaded_file.name
                                    )

                                all_chunks.extend(chunks)

                                new_documents.append({
                                    "name": uploaded_file.name,
                                    "size": uploaded_file.size,
                                    "chunks": len(chunks)
                                })

                            finally:

                                if os.path.exists(temp_path):
                                    os.remove(temp_path)

                            progress.progress(
                                (index + 1) / len(uploaded_files)
                            )

                    if not all_chunks:

                        st.error("No readable text was found.")

                    else:

                        with st.spinner(
                            "Building your document knowledge..."
                        ):

                            database = create_vector_database(all_chunks)

                        st.session_state.vector_database = database
                        st.session_state.documents = new_documents
                        st.session_state.messages = []

                        st.success("Documents processed successfully!")
                        st.rerun()

                except Exception as error:

                    st.error(f"Processing error: {error}")

    # FEATURE CARDS

    with right:

        st.markdown("### Explore your knowledge")
        st.caption("What you can do with DocuMind AI.")

        f1, f2 = st.columns(2)

        with f1:
            st.markdown("""
            <div class="feature-card">
                <div class="feature-icon">✧</div>
                <div class="feature-title">Smart Q&A</div>
                <div class="feature-description">
                Ask questions and receive answers based on your documents.
                </div>
            </div>
            """, unsafe_allow_html=True)

        with f2:
            st.markdown("""
            <div class="feature-card">
                <div class="feature-icon">⌕</div>
                <div class="feature-title">Knowledge search</div>
                <div class="feature-description">
                Find relevant information across your uploaded files.
                </div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        f3, f4 = st.columns(2)

        with f3:
            st.markdown("""
            <div class="feature-card">
                <div class="feature-icon">▤</div>
                <div class="feature-title">Source references</div>
                <div class="feature-description">
                Trace answers back to their original document pages.
                </div>
            </div>
            """, unsafe_allow_html=True)

        with f4:
            st.markdown("""
            <div class="feature-card">
                <div class="feature-icon">✦</div>
                <div class="feature-title">AI summaries</div>
                <div class="feature-description">
                Turn lengthy documents into concise explanations.
                </div>
            </div>
            """, unsafe_allow_html=True)

    # CHAT AREA

    st.markdown("---")
    st.markdown("### Intelligent conversation")
    st.caption("Ask questions about the content of your uploaded documents.")

    if st.session_state.vector_database is None:

        st.info(
            "Upload and process your documents to activate the AI workspace."
        )

    else:

        # DISPLAY CHAT HISTORY

        for message in st.session_state.messages:

            with st.chat_message(message["role"]):

                st.markdown(message["content"])

                if (
                    message["role"] == "assistant"
                    and message.get("sources")
                ):

                    with st.expander("📚 View sources"):

                        for source in message["sources"]:

                            name = source.get(
                                "document_name",
                                "Unknown document"
                            )

                            page_number = source.get("page")

                            if page_number:
                                st.write(
                                    f"📄 {name} | Page {page_number}"
                                )
                            else:
                                st.write(f"📄 {name}")

        # QUESTION INPUT

        question = st.chat_input(
            "Ask anything about your documents..."
        )

        # GENERATE ANSWER

        if question:

            st.session_state.messages.append({
                "role": "user",
                "content": question
            })

            with st.chat_message("user"):
                st.markdown(question)

            with st.chat_message("assistant"):

                with st.spinner("Searching your documents..."):

                    try:

                        result = answer_question(
                            question,
                            st.session_state.vector_database
                        )

                        st.markdown(result["answer"])

                        sources = result.get("sources", [])

                        with st.expander("📚 View sources"):

                            if not sources:
                                st.write("No sources available.")

                            for source in sources:

                                name = source.get(
                                    "document_name",
                                    "Unknown document"
                                )

                                page_number = source.get("page")

                                if page_number:
                                    st.write(
                                        f"📄 {name} | Page {page_number}"
                                    )
                                else:
                                    st.write(f"📄 {name}")

                        st.session_state.messages.append({
                            "role": "assistant",
                            "content": result["answer"],
                            "sources": sources
                        })

                    except Exception as error:

                        st.error(f"Answer generation failed: {error}")


# ==========================================
# DOCUMENT LIBRARY
# ==========================================

elif page == "Document Library":

    st.markdown("""
    <div class="hero">
        <div class="eyebrow">KNOWLEDGE MANAGEMENT</div>
        <h1>Your document library.</h1>
        <p>Explore your uploaded documents.</p>
    </div>
    """, unsafe_allow_html=True)

    if not st.session_state.documents:

        st.info("No documents uploaded yet.")

    else:

        st.markdown("### Your uploaded files")

        for document in st.session_state.documents:

            st.markdown(f"""
            <div class="document-card">
                <strong>📄 {document['name']}</strong><br>
                <span style="color:#64748B;font-size:13px">
                    {document['size'] / 1024:.1f} KB
                    &nbsp; • &nbsp;
                    {document['chunks']} text chunks
                </span>
            </div>
            """, unsafe_allow_html=True)


# ==========================================
# ABOUT
# ==========================================

elif page == "About":

    st.markdown("""
    <div class="hero">
        <div class="eyebrow">ABOUT THE PROJECT</div>
        <h1>Meet DocuMind AI.</h1>
        <p>
        An intelligent, source-grounded document assistant.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### How it works")

    st.markdown("""
    1. **Document ingestion:** Extract text from PDF, DOCX and TXT files.
    2. **Chunking:** Divide documents into smaller text sections.
    3. **Embeddings:** Convert text into numerical representations.
    4. **Vector database:** Store and retrieve relevant document chunks.
    5. **LLM generation:** Generate answers using retrieved context.
    6. **Source references:** Show the documents and pages used.
    """)

    st.markdown("---")

    st.markdown("### Technology stack")

    st.markdown("""
    - Python
    - Streamlit
    - LangChain
    - BGE-small embeddings
    - ChromaDB
    - Groq API
    """)

    st.markdown("---")
    st.caption("DocuMind AI • Document Intelligence")
