import streamlit as st
import tempfile
from transcribe import transcribe_audio
from similarity import calculate_similarity
from audio_features import extract_audio_features
from evaluation import (
    evaluate_similarity,
    calculate_audio_score,
    calculate_overall_score,
    generate_feedback
)

# -------------------- Page Configuration --------------------
st.set_page_config(
    page_title="Voice Based Concept Understanding Analyser",
    page_icon="🎤",
    layout="wide"
)

# -------------------- Sidebar --------------------
st.sidebar.title("📚 Project")
st.sidebar.success("Voice Based Concept Understanding Analyser")

st.sidebar.info("""
### Features
- 🎤 Audio Upload
- 📝 Speech-to-Text
- 🧠 Semantic Similarity
- 🎵 Audio Quality Analysis
- 📊 Overall Performance
- 📄 Download Report
""")

# -------------------- Title --------------------
st.title("🎤 Voice Based Concept Understanding Analyser")
st.markdown("---")

# -------------------- File Upload --------------------
uploaded_file = st.file_uploader(
    "Upload an audio file",
    type=["mp3", "wav", "m4a"]
)

# -------------------- Process Audio --------------------
if uploaded_file is not None:

    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as tmp:
        tmp.write(uploaded_file.read())
        temp_path = tmp.name

    try:
        with st.spinner("Analyzing audio... Please wait."):
            transcription = transcribe_audio(temp_path)
            features = extract_audio_features(temp_path)

        st.success("✅ Analysis Completed Successfully!")

    except Exception as e:
        st.error(f"Error while processing audio: {e}")
        st.stop()

    # -------------------- Audio Features --------------------
    st.subheader("🎵 Audio Features")

    for key, value in features.items():
        st.write(f"**{key}:** {value}")

    # -------------------- Transcription --------------------
    st.subheader("📝 Transcription")
    st.write(transcription)

    # -------------------- Expected Concept --------------------
    expected = st.text_area(
        "Enter the Expected Concept",
        placeholder="Example: Artificial Intelligence"
    )

    if expected:

        # -------------------- Similarity --------------------
        score = calculate_similarity(expected, transcription)
        similarity_percentage = score * 100

        # -------------------- Audio Feature Values --------------------
        duration = features.get("Duration (s)", 0)
        energy = features.get("Energy", 0)
        zcr = features.get("Zero Crossing Rate", 0)

        # -------------------- Evaluation --------------------
        level = evaluate_similarity(score)

        audio_score = calculate_audio_score(
            duration,
            energy,
            zcr
        )

        overall_score = calculate_overall_score(
            similarity_percentage,
            audio_score
        )

        feedback = generate_feedback(
            level,
            audio_score
        )

        # -------------------- Results --------------------
        st.markdown("## 📊 Evaluation Results")

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Similarity",
                f"{similarity_percentage:.2f}%"
            )

            st.metric(
                "Understanding Level",
                level
            )

        with col2:
            st.metric(
                "Audio Score",
                f"{audio_score:.2f}%"
            )

            st.metric(
                "Overall Score",
                f"{overall_score:.2f}%"
            )

        # -------------------- Progress Bars --------------------
        st.subheader("📈 Similarity Progress")
        st.progress(score)

        st.subheader("🎵 Audio Quality Progress")
        st.progress(audio_score / 100)

        # -------------------- Feedback --------------------
        st.subheader("💡 Feedback")
        st.info(feedback)

        # -------------------- Report --------------------
        report = f"""
VOICE BASED CONCEPT UNDERSTANDING REPORT

====================================

Transcription:
{transcription}

====================================

Expected Concept:
{expected}

====================================

Similarity Score:
{similarity_percentage:.2f}%

Understanding Level:
{level}

Audio Quality Score:
{audio_score:.2f}%

Overall Score:
{overall_score:.2f}%

====================================

Feedback:
{feedback}
"""

        st.download_button(
            label="📄 Download Report",
            data=report,
            file_name="analysis_report.txt",
            mime="text/plain"
        )

# -------------------- Footer --------------------
st.markdown("---")
st.caption("Developed using Streamlit and Google Generative AI")