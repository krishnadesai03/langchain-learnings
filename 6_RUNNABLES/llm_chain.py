from langchain.llms import OpenAI
from langchain_core.prompts import PromptTemplate
from langchain.chains import LLMChain

llm = OpenAI(model_name='gpt-3.5-turbo', temperature=0.7)

prompt = PromptTemplate(
    template='Suggest a catchy blog title about {topic}',
    input_variables=['topic']
)

chain = LLMChain(llm=llm, prompt=prompt)

topic = input('Enter a topic: ')
output = chain.run(topic)
print('Blog Title: ', output)