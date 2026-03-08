import streamlit as st
from transformers import pipeline
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("./logs/app.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


# 1. Load the model (Cached so it doesn't reload on every click)
@st.cache_resource
def load_summarizer():
    return pipeline("summarization", model="facebook/bart-large-cnn")

summarizer = load_summarizer()
st.title("AI Document Summarizer")
st.write("Upload a .txt file to generate a concise summary using BART.")
logger.info("Upload a .txt file to generate a concise summary using BART.")

# 2. File Uploader Widget
uploaded_file = st.file_uploader("Choose a text file", type="txt")

if uploaded_file is not None:
    # Read the file content
    article_text = uploaded_file.read().decode("utf-8")
    
    # Display a preview of the text
    with st.expander("View Original Text"):
        st.write(article_text)

    # 3. Trigger Summarization on Button Click
    if st.button("Summarize Article"):
        with st.spinner("Processing..."):
            try:
                summary = summarizer(
                    article_text, 
                    max_length=130, 
                    min_length=30, 
                    do_sample=False
                )
                
                st.subheader("Summary")
                st.success(summary[0]['summary_text'])
            except Exception as e:
                st.error(f"Error: {e}. The text might be too long for this model.")
                logger.error(f"Error loading models: {str(e)}")
                raise e
