from langchain.llms import OpenAI
from langchain_core.prompts import PromptTemplate

llm = OpenAI(model_name='gpt-3.5-turbo', temperature=0.7)

prompt = PromptTemplate(
    template='Suggest a catchy blog title about {topic}',
    input_variables=['topic']
)

topic = input('Enter a topic: ')

complete_prompt = prompt.invoke(topic = topic)

result = llm.predict(complete_prompt)
print('Blog Title: '. result)