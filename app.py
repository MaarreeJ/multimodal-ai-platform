import streamlit as st
from dotenv import load_dotenv

# Load ENV Variables
load_dotenv()

# Import Provider Router
from core.provider_router import get_provider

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

# Tabs
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📝 Text → Text",
    "🖼️ Image → Text",
    "🎤 Audio → Text",
    "🎨 Text → Image",
    "🎥 Video → Text"
])

# =========================================================
# TEXT → TEXT
# =========================================================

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

# =========================================================
# IMAGE → TEXT
# =========================================================

with tab2:

    st.subheader("Image → Text")

    uploaded_image = st.file_uploader(
        "Upload Image",
        type=["png", "jpg", "jpeg"]
    )

    if uploaded_image:

        st.image(uploaded_image, width=300)

        st.success("Image uploaded successfully")

        st.info("Image analysis module coming next")

# =========================================================
# AUDIO → TEXT
# =========================================================

with tab3:

    st.subheader("Audio → Text")

    uploaded_audio = st.file_uploader(
        "Upload Audio",
        type=["mp3", "wav", "m4a"]
    )

    if uploaded_audio:

        st.audio(uploaded_audio)

        st.success("Audio uploaded successfully")

        st.info("Whisper transcription module coming next")

# =========================================================
# TEXT → IMAGE
# =========================================================

with tab4:

    st.subheader("Text → Image")

    image_prompt = st.text_area(
        "Enter Image Prompt",
        placeholder="A futuristic AI city at night..."
    )

    if st.button("🎨 Generate Image"):

        st.info("Image generation module coming next")

# =========================================================
# VIDEO → TEXT
# =========================================================

with tab5:

    st.subheader("Video → Text")

    uploaded_video = st.file_uploader(
        "Upload Video",
        type=["mp4", "mov", "avi"]
    )

    if uploaded_video:

        st.video(uploaded_video)

        st.success("Video uploaded successfully")

        st.info("Video understanding module coming next")