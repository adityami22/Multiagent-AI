import os

import streamlit as st
from dotenv import load_dotenv
from streamlit.errors import StreamlitSecretNotFoundError

load_dotenv()


def get_api_key(name: str) -> str:
    value = os.getenv(name)
    if value:
        return value

    try:
        value = st.secrets[name]
    except (KeyError, StreamlitSecretNotFoundError) as error:
        raise RuntimeError(
            f"{name} is missing. Set it in the environment or Streamlit secrets."
        ) from error

    if not value:
        raise RuntimeError(
            f"{name} is empty. Set it in the environment or Streamlit secrets."
        )
    return str(value)
