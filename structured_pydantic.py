from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from typing import TypedDict,Annotated,Optional,Literal
from pydantic import BaseModel,Field
load_dotenv()
model=ChatOpenAI()
class review(BaseModel):
    key_points=list[str]=Field(description="write the keypoints for thre review")
    summary:str=Field(description="a brief summary of the review")
    sentiment=Literal['pos','neg']=Field(description="return the sentiment for the review positive either negative or neutral")
    
rev=model.with_structured_output(review)
res=rev.invoke('''a mobile hardware is not good and it started heating within few minutes after i start to use my mobile.sound also not good na d clear''')
print(res)