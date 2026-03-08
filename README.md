Streamlit-based Web Application designed to perform automatic text summarization using Artificial Intelligence. It acts as a bridge between a user-friendly interface and a powerful Deep Learning model

The app uses a pre-trained Transformer model called BART (Bidirectional and Auto-Regressive Transformers), specifically facebook/bart-large-cnn.
Encoder-Decoder Architecture: BART is designed to "read" an input text (Encoder) and "write" a condensed version of it (Decoder).
Caching: The @st.cache_resource decorator ensures the heavy model is loaded into your computer's memory only once, making subsequent summaries much faster.

Workflow
The program follows a linear data pipeline:
Ingestion: It reads the uploaded file and decodes the raw bytes into a UTF-8 string.
Processing: The text is sent to the BART pipeline with specific constraints (a maximum summary length of 130 words and a minimum of 30).
Output: The AI-generated summary is displayed in a green "Success" box.
