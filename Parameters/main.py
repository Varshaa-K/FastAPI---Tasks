# Book Management System
from fastapi import FastAPI, Query, Cookie, HTTPException, Form, File, UploadFile
from pydantic import BaseModel, Field
from typing import Annotated, Literal
from uuid import UUID, uuid4
app = FastAPI()

class Book_request(BaseModel):
	book_id : int 
	title : str
	author_id :int
	genre: str
	publication_year: int
	total_copies: int
	available_copies:int
	price: float
	is_available: bool
	
	model_config ={
	"json_schema_extra":{
	"examples":[{
		    "book_id": 106,
            "title": "Python Basics",
            "author_id": 1,
            "genre": "Technology",
            "publication_year": 2024,
            "total_copies": 5,
            "available_copies": 3,
            "price": 450.50,
            "is_available": True
    }]}}

class Book_filter(BaseModel):
    title: str
    available_copies: int = Field(ge=0)
    price: float = Field(gt=30)
    model_config = {
        "extra" : "forbid"}


filter = Book_filter(available_copies=2, price=40.0,title="Designing Data-Intensive Applications")
print(filter.model_dump())

class AvailableBooks(BaseModel):
    is_available: bool


books = [
    {
        "book_id": 101,
        "title": "Designing Data-Intensive Applications",
        "author_id": 1,
        "genre": "Technology",
        "publication_year": 2017,
        "total_copies": 4,
        "available_copies": 2,
        "price": 45.99,
        "is_available": True
    },
    {
        "book_id": 102,
        "title": "Data Strategy",
        "author_id": 2,
        "genre": "Business",
        "publication_year": 2020,
        "total_copies": 3,
        "available_copies": 3,
        "price": 39.99,
        "is_available": True
    },
    {
        "book_id": 103,
        "title": "Fundamentals of Data Engineering",
        "author_id": 0,
        "genre": None,
        "publication_year": 2016,
        "total_copies": 0,
        "available_copies": 0,
        "price": 23.99,
        "is_available": False
    }
]


""" Path Parameters and its types in FastAPI """
# GET ALL THE BOOKS
@app.get("/books")
def get_all_books():
   return books

# FETCH A BOOK BY ID with Interger Path Parameter
@app.get("/books/id/{book_id}")
def get_book_by_id(book_id:int):
	for book in books:
		if book["book_id"] == book_id:
			return book
	return {"message": "Book not found"}

# FETCH A BOOK BY GENRE with String Path Parameter
@app.get("/books/genre/{genre}")
def get_book_by_genre(genre:str):
	for book_genre in books:
		if book_genre["genre"] == genre:
			return book_genre
	return {"message": "Book not found"}


# FETCH A BOOK BY PRICE with Float Path Parameter
@app.get("/books/price/{price}")
def get_books_by_price(price:float):
	for book_price in books:
		if book_price["price"] == price:
			return book_price
	return {"message": "Book not found"}

# FETCH A BOOK BY AVAILABILITY with Boolean Query Parameter
@app.get("/books/")
def get_books_by_available(is_available:bool):
    available_books = []
    for books_available in books:
        if books_available["is_available"] == True:
            available_books.append(books_available)
        return {"books": available_books }

# CREATE A NEW BOOK
@app.post("/books/")
def post_new_books(new_book:Book_request):
	books.append(new_book.dict())
	return {"message": "Book added successfully"}

# Query Parameters with Multiple Parameters
@app.get("/books/search")
def get_books_available_and_total_copies(total_copies:int, available_copies:int):
	for book in books:
		if book["total_copies"] == total_copies and book["available_copies"] == available_copies:
				return book


# Numeric Validation with Query Parameters (GET THE BOOKS PUBLISHED AFTER 2017)
@app.get("/books/filter")
def get_publication_year(publication_year: int= Query(ge=2017)):
    result = []
    for book in books:
        if book["publication_year"] >= publication_year:
            result.append(book)
    return result

@app.get("/books/fetch_all/")
def get_values_by_huge_query(filter_query:Annotated[Book_filter ,Query()]):
	return filter_query


# Update the availability of a book based on its ID (Using mix of Path and Query Parameters)
@app.put("/books/{book_id}")
def update_book_availability(book_id: int,filter_query: Annotated[AvailableBooks, Query()]):
    for book in books:
        if book["book_id"] == book_id:

            if book["available_copies"] == 0:
                book["available_copies"] = 1
                book["is_available"] = True

                return {
                    "message": "Book availability updated successfully",
                    "book": book
                }

            return {
                "message": "Available copies are not zero",
                "book": book
            }

    return {"message": "Book not found"}


# COOKIE PARAMETERS (GET THE PREFERED GENRE OF THE USER)
@app.get("/books/preference/")
def get_genre_preference(prefered_genre:Annotated[str| None, Cookie()] =None):
	return {
		"Prefered_genre":prefered_genre, "status_code": 200, "message": "Prefered genre fetched successfully"
	} 


class purchase_request(BaseModel):
	customer_name: str
	book_id : int
	quantity : int 
	payment_method :str

class purchase_response(BaseModel):
	purchase_id : int
	customer_name : str
	book_title: str
	quantity: int
	total_amount: float
	status: str

# Purchase a book and get the purchase response (RESPONSE MODEL)
@app.post("/books/purchase/", response_model=purchase_response)
def get_book_purchase_response(purchase: purchase_request):
    for book in books:
        if book["book_id"] == purchase.book_id:
            if book["available_copies"] >= purchase.quantity:
                total_amount = book["price"] * purchase.quantity
                book["available_copies"] = book["available_copies"] - purchase.quantity
                return {
                    "purchase_id": 1001,
                    "customer_name": purchase.customer_name,
                    "book_title": book["title"],
                    "quantity": purchase.quantity,
                    "total_amount": total_amount,
                    "status": "Purchase successful"
                }

    raise HTTPException(status_code=404, detail="Book not found or insufficient stock")

# FORM PARAMETERS (GET THE BOOK DETAILS USING FORM PARAMETERS)
@app.post("/books/form/")
def create_book(
    title: Annotated[str, Form()],
    price: Annotated[float, Form()],
    author_id: int = Form(...)
    
):
    return {
        "title": title,
        "author_id": author_id,
        "price": price
    }

# FORM PARAMETERS (GET THE BOOK DETAILS USING FORM PARAMETERS WITH Pydantic MODEL)
@app.post("/books/form_data/")
def create_book_form_data(
    form_data:Annotated[Book_filter, Form()]):
    return form_data

@app.post("/book_form_data_with_multiple_models/")
def create_book_form_data_with_multiple_models(
    available_books: Annotated[AvailableBooks, Form()],
    filter_data: Annotated[Book_filter, Form()]
):
    return {
        "available_books": available_books,
        "filter_data": filter_data
    }

# FILE UPLOAD 
@app.post("/books/upload/")
async def upload_book_cover(
    file: UploadFile = File(...)
):
    return {
        "filename": file.filename,
        "content_type": file.content_type
    }

@app.post("/books/file_data/")
def upload_book_file_data(
    name: Annotated[str, Form()],
    file: UploadFile = File(...)
):
    return {
        "name": name,
        "filename": file.filename,
        "content_type": file.content_type
    }