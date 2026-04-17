from fastapi import FastAPI, Depends
from app.routing import todo
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

app = FastAPI()

@app.get('/')
def root():
    return {
        'message': 'Hello, FastAPI'
    }


app.include_router(todo.router)

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request, exc):
    errors = exc.errors()
    formatted_errors = {}
    for error in errors:
        print(f'The error is: {error}')
        formatted_errors[error['loc'][-1]] = error['msg']

    return JSONResponse({'message':'Validation Error', 'errors': formatted_errors}, status_code=422)