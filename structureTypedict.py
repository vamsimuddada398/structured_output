from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from typing import TypedDict,Annotated,Literal,Optional
load_dotenv()

model=ChatOpenAI()
#schema:
class review(TypedDict):
    key_points:Annotated[list[str],'write the main key points for the review']
    summary:Annotated[str,'write a brief summary for the review']
    sentiment:Annotated[Literal['pos','neg'],'return the sentiment ofn the review either positive ,negative or neutral']
    pros:Annotated[Optional[list[str]],'write the pros of this review']
    cons:Annotated[Optional[list[str]],'write the cons of the review']
    name:Annotated[Optional[str],'write the name of the reviewer']

structure=model.with_structured_output(review)
rev="""a mobile hardware is not good and it started heating within few minutes after i start to use my mobile.sound also not good na d clear """
res=structure.invoke(rev)
print(res)
print(type(res))


    