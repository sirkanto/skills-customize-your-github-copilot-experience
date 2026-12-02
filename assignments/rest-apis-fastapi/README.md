# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Build a REST API using FastAPI to create, retrieve, update, and delete application data while practicing request models and HTTP response codes.

## 📝 Tasks

### 🛠️ Create a FastAPI Application

#### Description
Set up a FastAPI application and define a resource that can be retrieved from the API.

#### Requirements
Completed program should:

- Install FastAPI and an ASGI server such as Uvicorn.
- Create a FastAPI application named `app`.
- Define an in-memory collection of at least three resources.
- Create a `GET /` route that returns an API welcome message.
- Create a `GET /items` route that returns the collection.
- Create a `GET /items/{item_id}` route that returns one matching item or a `404` response.

### 🛠️ Add Request Validation

#### Description
Use a Pydantic model to validate data sent to an endpoint that creates a new resource.

#### Requirements
Completed program should:

- Define a Pydantic model with a string `name` field and a numeric `price` field.
- Use the model as the request body for a `POST /items` route.
- Assign a unique integer ID to each newly created item.
- Return the newly created item with HTTP status `201`.
- Example request body:
  ```json
  {"name": "Notebook", "price": 12.50}
  ```

### 🛠️ Implement Resource Updates

#### Description
Complete the API by allowing clients to update and delete resources.

#### Requirements
Completed program should:

- Create a `PUT /items/{item_id}` route that validates an updated item and replaces it.
- Return `404` when the item ID does not exist.
- Create a `DELETE /items/{item_id}` route that removes the matching item.
- Return the deleted item or a `404` response.
- Verify every route by sending requests through FastAPI's interactive API documentation.
