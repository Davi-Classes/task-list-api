import uuid
from fastapi import FastAPI, HTTPException, Response, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, ConfigDict
from pydantic.alias_generators import to_camel


class Task(BaseModel):
    id: uuid.UUID
    name: str
    completed: bool = False

    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel)


class TaskIn(BaseModel):
    name: str


tasks: list[Task] = []
app = FastAPI(title="Task List API")


@app.get("/tasks")
def get_tasks() -> list[Task]:
    return tasks


@app.post("/tasks", status_code=status.HTTP_201_CREATED)
def create_task(body: TaskIn) -> Task:
    new_task = Task(id=uuid.uuid4(), name=body.name)
    tasks.append(new_task)
    return new_task


@app.patch("/tasks/{id}/complete", status_code=status.HTTP_202_ACCEPTED)
def complete_task(id: uuid.UUID):
    for task in tasks:
        if task.id == id:
            task.completed = True
            return Response(content="", status_code=status.HTTP_202_ACCEPTED)

    raise HTTPException(
        detail="Tarefa não encontrada.", status_code=status.HTTP_404_NOT_FOUND
    )


@app.patch("/tasks/{id}/uncomplete", status_code=status.HTTP_202_ACCEPTED)
def uncomplete_task(id: uuid.UUID):
    for task in tasks:
        if task.id == id:
            task.completed = False
            return Response(content="", status_code=status.HTTP_202_ACCEPTED)

    raise HTTPException(
        detail="Tarefa não encontrada.", status_code=status.HTTP_404_NOT_FOUND
    )


@app.delete("/tasks/{id}", status_code=status.HTTP_202_ACCEPTED)
def delete_task(id: uuid.UUID):
    for i, task in enumerate(tasks):
        if task.id == id:
            tasks.pop(i)
            return Response(content="", status_code=status.HTTP_202_ACCEPTED)

    raise HTTPException(
        detail="Tarefa não encontrada.", status_code=status.HTTP_404_NOT_FOUND
    )


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
