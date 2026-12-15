import streamlit as st
from pathlib import Path

st.set_page_config(page_title="Meal Plan Assignment")

st.title("7-Day Meal Plan Assignment")
st.subheader("Upload Prompt Testing Screenshots")

for i in range(1, 3):
    photo = st.file_uploader(
        f"Upload Run {i} Screenshot",
        type=["png", "jpg", "jpeg"],
        key=f"run_{i}"
    )

    if photo is not None:
        st.image(photo, caption=f"Run {i} Output")

        if st.button(f"Save Run {i}"):
            extension = Path(photo.name).suffix
            path = Path(__file__).parent / f"Run_{i}{extension}"
            path.write_bytes(photo.getbuffer())
            st.success(f"Run {i} saved successfully!")
