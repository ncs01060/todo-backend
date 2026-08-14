from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import json
import os
import uuid
from datetime import datetime, date
from typing import List, Optional

app = FastAPI()

FILE_PATH = 'word.json'

def datetime_to_json_formatting(o):
    if isinstance(o, (date, datetime)):
        return o.strftime('%Y%m%d')
    raise TypeError("Type not serializable")

class TodoUpload(BaseModel):
    text: str
    complated: bool
    endDay: datetime
    category: str

class TodoUpdate(BaseModel):
    id: str
    text: Optional[str] = None
    complated: Optional[bool] = None

class TodoDelete(BaseModel):
    id: str


def read_json_file() -> list:
    if os.path.exists(FILE_PATH) and os.path.getsize(FILE_PATH) > 0:
        with open(FILE_PATH, 'r', encoding='utf-8') as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return []
    return []

def write_json_file(data: list):
    with open(FILE_PATH, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent="\t", default=datetime_to_json_formatting)



@app.get("/")
def main_page():
    return {"Hello": "World"}

@app.get("/getTodo")
def get_todo():
    return read_json_file()

@app.post("/upload")
def upload_todo(todo: TodoUpload):
    data_list = read_json_file()
    
    new_todo = todo.model_dump()
    new_todo['id'] = str(uuid.uuid4())
    new_todo['endDay'] = todo.endDay.strftime('%Y%m%d')
    new_todo['createDay'] = datetime.now().strftime('%Y%m%d')
    
    data_list.append(new_todo)
    write_json_file(data_list)
    
    return new_todo

@app.post("/update")
def update_todo(todo: TodoUpdate):
    data_list = read_json_file()
    updated = False
    
    for item in data_list:
        if item['id'] == todo.id:
            if todo.text is not None:
                item['text'] = todo.text
            if todo.complated is not None:
                item['complated'] = todo.complated
            updated = True
            break
            
    if not updated:
        raise HTTPException(status_code=404, detail="Todo item not found")
        
    write_json_file(data_list)
    return {"status": "success", "message": "Updated successfully"}

@app.post("/delete")
def delete_todo(todo: TodoDelete):
    data_list = read_json_file()
    
    filtered_list = [item for item in data_list if item['id'] != todo.id]
    
    if len(data_list) == len(filtered_list):
        raise HTTPException(status_code=404, detail="Todo item not found")
        
    write_json_file(filtered_list)
    return {"status": "success", "message": "Deleted successfully"}
