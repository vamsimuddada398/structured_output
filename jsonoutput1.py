from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
from langchain.prompts import PromptTemplate
from langchain.output_parsers import JsonOutputToolsParser
from dotenv import load_dotenv
load_dotenv()
topic=input()
llm=HuggingFaceEndpoint(repo_id="meta-llama/Meta-Llama-3.1-70B-Instruct",task='text-generartion')
model=ChatHuggingFace(llm=llm)
parser=JsonOutputToolsParser()
prompt=PromptTemplate(template="give a summary on {topic} \n {format_instruction}",input_variables=['topic'],
                      partial_variables={'format_instruction':parser.get_format_instructions()})
chain=prompt | model | parser
res=chain.invoke({'topic':topic})
print(res)