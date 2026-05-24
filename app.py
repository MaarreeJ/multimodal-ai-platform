import base64
import streamlit as st
from dotenv import load_dotenv

# Load ENV Variables
load_dotenv()

from services.youtube_service import (
    YouTubeService
)


from services.vision_service import (
    VisionService
)

# Import Provider Router
from core.provider_router import get_provider
from modules.rag_pipeline import RAGPipeline

from services.whisper_service import (
    WhisperService
)


from services.video_service import (
    VideoService
)

from services.dalle_service import (
    DALLEService
)


# Streamlit Page Config
st.set_page_config(
    page_title="Multimodal AI Hub",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load Custom CSS
def load_css():

    with open("assets/style.css") as f:

        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

load_css()

# App Title
st.title("🚀 Multimodal AI Platform")

st.markdown(
    "Developer-oriented interface for multi-modal AI operations"
)

# Sidebar Header
st.sidebar.header("⚙️ Configuration")

# Providers
providers = [
    "OpenAI",
    "Claude",
    "Gemini",
    "Groq",
    "OpenRouter"
]

provider = st.sidebar.selectbox(
    "Select Provider",
    providers
)

# Model Configurations
MODEL_CONFIG = {

    "OpenAI": [
        "gpt-4o-mini",
        "gpt-4o"
    ],

    "Claude": [
        "claude-3-5-sonnet-latest"
    ],

    "Gemini": [
        "gemini-1.5-flash",
        "gemini-1.5-pro"
    ],

    "Groq": [
        "llama-3.3-70b-versatile",
        "mixtral-8x7b-32768"
    ],

    "OpenRouter": [
        "mistralai/mistral-7b-instruct"
    ]
}

# Model Dropdown
models = MODEL_CONFIG.get(provider, [])

model = st.sidebar.selectbox(
    "Select Model",
    models
)

# Temperature Slider
temperature = st.sidebar.slider(
    "Temperature",
    min_value=0.0,
    max_value=1.0,
    value=0.7,
    step=0.01
)

# Max Tokens
max_tokens = st.sidebar.number_input(
    "Max Tokens",
    min_value=1,
    max_value=8192,
    value=1024,
    step=1
)

# Provider Instance
provider_instance = get_provider(provider)
rag_pipeline = RAGPipeline()
vision_service = VisionService()
whisper_service = WhisperService()
dalle_service = DALLEService()
video_service = VideoService()
youtube_service = YouTubeService()


# Tabs
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "📝 Text → Text",
    "🖼️ Image → Text",
    "🎤 Audio → Text",
    "🎨 Text → Image",
    "🎥 Video → Text",
    "📚 PDF RAG"
])


# TEXT → TEXT#


with tab1:

    st.subheader("Text Generation")

    prompt = st.text_area(
        "Enter Prompt",
        placeholder="Explain quantum computing in simple terms...",
        height=180
    )

    if st.button("🚀 Generate Text"):

        if not prompt.strip():

            st.warning("Please enter a prompt")

        else:

            with st.spinner("Generating response..."):

                try:

                    response = provider_instance.text_generation(
                        prompt,
                        model
                    )

                    st.markdown("### Response")

                    st.markdown(
                        f"""
                        <div class="response-box">
                            {response}
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                except Exception as e:

                    st.error(f"Error: {str(e)}")


# IMAGE → TEXT#


with tab2:

    st.subheader("🖼️ Image → Text")

    uploaded_image = st.file_uploader(
        "Upload Image",
        type=["png", "jpg", "jpeg"]
    )

    image_prompt = st.text_area(
        "Image Prompt",
        placeholder="Describe this image..."
    )

    if uploaded_image:

        save_path = (
            f"uploads/{uploaded_image.name}"
        )

        with open(save_path, "wb") as f:

            f.write(
                uploaded_image.getbuffer()
            )

        st.image(
            uploaded_image,
            width=350
        )

        st.success(
            "Image uploaded successfully"
        )

        if st.button(
            "🔍 Analyze Image"
        ):

            with st.spinner(
                "Analyzing image..."
            ):

                try:

                    response = (
                        vision_service.analyze_image(
                            save_path,
                            image_prompt
                        )
                    )

                    st.markdown(
                        "### Vision Response"
                    )

                    st.markdown(
                        f"""
                        <div class="response-box">
                            {response}
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                except Exception as e:

                    st.error(
                        f"Error: {str(e)}"
                    )


# AUDIO → TEXT#


with tab3:

    st.subheader("🎤 Audio → Text")

    uploaded_audio = st.file_uploader(
        "Upload Audio",
        type=["mp3", "wav", "m4a"]
    )

    if uploaded_audio:

        save_path = (
            f"uploads/{uploaded_audio.name}"
        )

        with open(save_path, "wb") as f:

            f.write(
                uploaded_audio.getbuffer()
            )

        st.audio(uploaded_audio)

        st.success(
            "Audio uploaded successfully"
        )

        if st.button(
            "🎤 Transcribe Audio"
        ):

            with st.spinner(
                "Transcribing audio..."
            ):

                try:

                    transcript = (
                        whisper_service.transcribe(
                            save_path
                        )
                    )

                    st.markdown(
                        "### Transcript"
                    )

                    st.markdown(
                        f"""
                        <div class="response-box">
                            {transcript}
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                except Exception as e:

                    st.error(
                        f"Error: {str(e)}"
                    )


# TEXT → IMAGE#


with tab4:

    st.subheader("🎨 Text → Image")

    image_prompt = st.text_area(
        "Enter Image Prompt",
        placeholder="A futuristic AI city at night..."
    )

    if st.button(
        "🎨 Generate Image"
    ):

        if not image_prompt.strip():

            st.warning(
                "Please enter image prompt"
            )

        else:

            with st.spinner(
                "Generating image..."
            ):

                try:

                    image_base64 = (
                        dalle_service.generate_image(
                            image_prompt
                        )
                    )

                    image_bytes = (
                        base64.b64decode(
                            image_base64
                        )
                    )

                    st.markdown(
                        "### Generated Image"
                    )

                    st.image(
                        image_bytes,
                        use_container_width=True
                    )

                except Exception as e:

                    st.error(
                        f"Error: {str(e)}"
                    )

# VIDEO → TEXT#


with tab5:

    st.subheader("🎥 Video → Text")


    # YOUTUBE VIDEO#


    youtube_url = st.text_input(
        "Paste YouTube URL"
    )

    if st.button(
        "⬇️ Download YouTube Video"
    ):

        if youtube_url.strip():

            with st.spinner(
                "Downloading video..."
            ):

                try:

                    downloaded_path = (
                        youtube_service.download_video(
                            youtube_url
                        )
                    )

                    st.success(
                        "YouTube video downloaded."
                    )

                    transcript = (
                        video_service.process_video(
                            downloaded_path
                        )
                    )

                    st.markdown(
                        "### Video Transcript"
                    )

                    st.markdown(
                        f"""
                        <div class="response-box">
                            {transcript}
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                except Exception as e:

                    st.error(
                        f"Error: {str(e)}"
                    )

    st.divider()

   
    # LOCAL VIDEO UPLOAD#
 

    uploaded_video = st.file_uploader(
        "Upload Video",
        type=["mp4", "mov", "avi"]
    )

    if uploaded_video:

        save_path = (
            f"uploads/{uploaded_video.name}"
        )

        with open(save_path, "wb") as f:

            f.write(
                uploaded_video.getbuffer()
            )

        st.video(uploaded_video)

        st.success(
            "Video uploaded successfully"
        )

        if st.button(
            "🎥 Analyze Uploaded Video"
        ):

            with st.spinner(
                "Processing video..."
            ):

                try:

                    transcript = (
                        video_service.process_video(
                            save_path
                        )
                    )

                    st.markdown(
                        "### Video Transcript"
                    )

                    st.markdown(
                        f"""
                        <div class="response-box">
                            {transcript}
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                except Exception as e:

                    st.error(
                        f"Error: {str(e)}"
                    )


# PDF RAG#


with tab6:

    st.subheader("📚 PDF RAG Assistant")

    uploaded_pdf = st.file_uploader(
        "Upload PDF",
        type=["pdf"]
    )

    if uploaded_pdf:

        save_path = (
            f"uploads/{uploaded_pdf.name}"
        )

        with open(save_path, "wb") as f:

            f.write(
                uploaded_pdf.getbuffer()
            )

        st.success(
            "PDF uploaded successfully"
        )

        with st.spinner(
            "Processing PDF..."
        ):

            result = rag_pipeline.ingest_pdf(
                save_path
            )

            st.success(result)

    rag_query = st.text_area(
        "Ask Questions From PDF",
        placeholder="Summarize this document..."
    )

    if st.button(
        "🔍 Generate RAG Answer"
    ):

        if not rag_query.strip():

            st.warning(
                "Please enter a question"
            )

        else:

            with st.spinner(
                "Generating answer..."
            ):

                try:

                    answer = rag_pipeline.query(
                        rag_query
                    )

                    st.markdown(
                        "### RAG Response"
                    )

                    st.markdown(
                        f"""
                        <div class="response-box">
                            {answer}
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                except Exception as e:

                    st.error(
                        f"Error: {str(e)}"
                    )