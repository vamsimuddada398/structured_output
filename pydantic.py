from pydantic import BaseModel,EmailStr,Field
from typing import Annotated,Optional,Literal
class vamsi(BaseModel):
    name:str='nitish'
    age:Optional[int]=None
    email:EmailStr='abc@gmail.com'
    cgpa:float=Field(gt=0,lt=10,default=5,description='a decimal value represents a cgpa of a student')
    #coerce:implict data conversion
    #builtin validation
    #field function-->default values,constraints,description,regex
new_person={'name':'vikash','age':'4','email':'vikashallada04@gmail.com'}
student=vamsi(**new_person)
print(student.name)
print(dict(student))
student_json=student.model_dump_json()
print(student_json)
#returns pydantic object-->convert to json/dict