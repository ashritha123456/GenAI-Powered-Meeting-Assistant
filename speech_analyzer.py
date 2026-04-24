import torch
import os
import gradio as gr

from transformers import pipeline
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain

from ibm_watson_machine_learning.foundation_models import Model
from ibm_watson_machine_learning.foundation_models.extensions.langchain import WatsonxLLM
from ibm_watson_machine_learning.metanames import GenTextParamsMetaNames as GenParams

# ---------------- LLM ---------------- #

my_credentials = {
    "url": "https://us-south.ml.cloud.ibm.com"
}

params = {
    GenParams.MAX_NEW_TOKENS: 800
}

LLAMA2_model = Model(
    model_id="meta-llama/llama-3-2-11b-instruct",
    credentials=my_credentials,
    params=params,
    project_id="skills-network"
)

llm = WatsonxLLM(LLAMA2_model)

# ---------------- Prompt Template ---------------- #

temp = """
<s><<SYS>>
List the key points with details from the context:
[INST] The context : {context} [/INST]
<</SYS>>
"""

pt = PromptTemplate(
    input_variables=["context"],
    template=temp
)

prompt_to_LLAMA2 = LLMChain(llm=llm, prompt=pt)

# ---------------- Speech to Text ---------------- #

def transcript_audio(audio_file):

    pipe = pipeline(
        "automatic-speech-recognition",
        model="openai/whisper-tiny.en",
        chunk_length_s=30
    )

    transcript_txt = pipe(audio_file)["text"]

    result = prompt_to_LLAMA2.run(transcript_txt)

    return result

# ---------------- Gradio ---------------- #

audio_input = gr.Audio(sources="upload", type="filepath")
output_text = gr.Textbox()

iface = gr.Interface(
    fn=transcript_audio,
    inputs=audio_input,
    outputs=output_text
)

iface.launch(server_name="0.0.0.0", server_port=7860)