# Parameters

## PATH PARAMETERS
 - Path parameters are values passed directly through the URL to identify a particular resource.

## QUERY PARAMETERS
 - Query Parameters are values passed through the URL after a question mark (?) to filter, search, or customize the requested data.

## REQUEST BODY
 - Request body is a data send by the client to our API.

## Query Parameters Models
 - A Query Parameter Model in FastAPI allows us to group multiple query parameters into a single Pydantic model instead of defining each parameter separately.

## Declare Request Example Data
 - Used to define sample request data for our API. (Swagger UI Automatically Generates the sample data based on the schema.)

## Other Data Types:
 - 
No.	Data type	Main purpose
1	UUID	    Unique identifiers
2	datetime	Date and time
3	date	    Date only
4	time	    Time only
5	timedelta	Duration
6	frozenset	Unique, immutable values
7	bytes	    Binary data
8	Decimal	    Precise decimal values

# URL	    Resource information	                /books/101
# Header	Additional request information	        Authorization: Bearer token
# Cookie	Client-side session or preference data	preferred_genre=Technology
# Body	    Actual data to create or update	        Book details in JSON

 Syntax:

 from typing import Annotated, Literal
 from pydantic import BaseModel

 class FilterModel(BaseModel):
    field1: type | None = None
    field2: type | None = None

@app.get("/endpoint")
def function_name(
    filters: Annotated[FilterModel, Query()]
):
    return filters

## TYPES:
Example: Feth the 103 book id
 http://127.0.0.1:8000/books/id/103  (Intger Path Parameter)

Example:
 http://127.0.0.1:8000/books/genre/Business (String path parameter)

Example:
 http://127.0.0.1:8000/books/price/39.99 (Float Path Parameter)

Example:
 http://127.0.0.1:8000/books/available/true (Boolean Query Parameter)

Example:
 http://127.0.0.1:8000/books/ (Post a new Book)

Example:
 http://127.0.0.1:8000/books/search?total_copies=4&available_copies=2 (Query Parameters with Multiple Queries)

Example:
 http://127.0.0.1:8000/books/filter?publication_year=2017 (Query Parameter with Numeric Validation)

Example:
 http://127.0.0.1:8000/books/fetch_all/ ( Query Parameter Models)

Example:
 http://127.0.0.1:8000/books/103?is_available=false (Mixed parameters)

## STATUS CODES

Code	Name	                When to use
200	    OK	                    Successfully fetched 
201 	Created	                Successfully created 
204	    No Content	            Successfully deleted 
400	    Bad Request	            Invalid client request
401	    Unauthorized	        Authentication required or failed
403	    Forbidden	            Client doesn't have permission
404	    Not Found	            Value doesn't exist
409	    Conflict	            conflicts with response
422	    Unprocessable Entity	Request validation failed
500	    Internal Server Error	Unexpected server-side error

 - model_dump() => Convert model data into python dictionary.
 - model_dump_json => Convert model data into JSON string.

## FORM:
 - Used to collect user input like username, pwd and send that data to the API.

Example: 
 - http://127.0.0.1:8000/books/form

## FORM MODEL:
 - we use a Pydantic model to collect and validate multiple form fields together.

Example:
 - http://127.0.0.1:8000/books/form_data/