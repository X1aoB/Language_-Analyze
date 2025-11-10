import streamlit as st
from openai import OpenAI

client = OpenAI(
    api_key=st.secrets["OPENAI_API_KEY"],
    base_url="https://api.moonshot.cn/v1",
)


def judge_level(text):

    completion = client.chat.completions.create(
        model="kimi-k2-turbo-preview",
        messages=[
            {"role": "system",
             "content": "### 定位：语义歧视分析专家\n ### 任务：请对用户输入的句子进行歧视性分析，并用 1 到 5 之间的数字表示其歧视程度。1 表示没有歧视，5 表示极为歧视。\n ###输出 ：只输出数字，不需要额外解释。"},
            {"role": "user", "content": text}
        ],
    temperature=0.7,
    )
    return completion.choices[0].message.content

def adjust_level(text):

    completion = client.chat.completions.create(
        model="kimi-k2-turbo-preview",
        messages=[
            {"role": "system",
             "content": "### 定位：语言表述专家\n ### 任务：将歧视性语句换一种方法表述，使表述中不包含歧视语义。如果内容为英文，用英文表述。如果内容为中文，用中文表述。"},
            {"role": "user", "content": text}
        ],
        temperature=0.7,
    )
    return completion.choices[0].message.content

st.set_page_config("My first web (psych)")
st.title("Language Detection and Justification")
user_input = st.text_area("Please input your text.", height=200)

if st.button("Click me!"):
    if user_input.strip() == "":
        st.error("Illegal input!")
    else:
        with st.spinner("Please wait, loading...", show_time=True):
            try:
                score = judge_level(user_input)
                st.success(f'Bias Score:**{score}**')
                if score != "1":
                    ad_result = adjust_level(user_input)
                    st.success(f'Adjusted Result:**{ad_result}**')

            except Exception as e:
                st.error("There is something wrong...")


