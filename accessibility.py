import streamlit as st
def apply_accessibility():
    st.markdown("""
    <style>
    :root{--ll-scale:1.0}
    html{font-size:calc(16px * var(--ll-scale))}
    body.high-contrast .stApp,body.high-contrast .stMarkdown,body.high-contrast .ll-card,body.high-contrast .ll-hero{background:#000!important;color:#fff!important}
    body.high-contrast h1,body.high-contrast h2,body.high-contrast h3,body.high-contrast p,body.high-contrast span,body.high-contrast label{color:#fff!important}
    body.high-contrast .stButton>button{background:#FFD966!important;color:#000!important;border:2px solid #fff!important}
    </style>""",unsafe_allow_html=True)
    with st.sidebar.expander("Accessibility",expanded=False):
        scale=st.slider("Text size",0.9,1.5,1.0,0.05,key="ll_text_scale")
        contrast=st.toggle("High-contrast mode",key="ll_high_contrast")
        st.caption("Keyboard navigation, semantic labels, and screen-reader-friendly controls are included.")
    st.markdown(f"""<script>
    document.documentElement.style.setProperty('--ll-scale',{scale});
    document.body.classList.toggle('high-contrast',{str(contrast).lower()});
    </script>""",unsafe_allow_html=True)
def speak(text):
    safe=text.replace('"',"'")
    st.components.v1.html(f"""<script>
    if('speechSynthesis' in window){{window.speechSynthesis.cancel();
    const u=new SpeechSynthesisUtterance("{safe}");window.speechSynthesis.speak(u);}}
    </script>""",height=0)
