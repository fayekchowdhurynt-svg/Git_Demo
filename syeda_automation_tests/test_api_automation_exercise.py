import requests
import json

def test_get_all_products():
    #create the request and store the response in the response object
    response = requests.get(" https://automationexercise.com/api/productsList")

    #step 1: assert the status code
    assert response.status_code == 200

    #step 2: open the package use the code below to move the data in a variable
    #response.text is the raw answer as plain text so we can see data if needed
    data = json.loads(response.text)
    print(json.dumps(data, indent=2)) #indent = 2 makes the Json easy to read
    #print(data)

    #mandatory of asserting certain text or values in the response body
    #does the text contain a word
    assert "products" in response.text
    
def test_post_to_all_products_list():
    #create the request and store the response
    response = requests.post("https://automationexercise.com/api/productsList")

    #assertion status code
    assert response.status_code == 200

    #assertion for checking specific values in a response body
    data = json.loads(response.text)
    assert data["responseCode"] == 405
    assert data["message"] == "This request method is not supported." 
    
def test_get_all_brands_list():
    # Send the GET request and store the response.
    response = requests.get("https://automationexercise.com/api/brandsList")

    # Assert the HTTP status code.
    assert response.status_code == 200

    # Read and print the JSON response.
    data = json.loads(response.text)
    print(json.dumps(data, indent=2))

    # Check that the response contains a nonempty brands list.
    assert data["responseCode"] == 200
    
    #chatgpt
    #assert len(response_data["brands"]) > 0
    #assert "brand" in response_data["brands"][0]
    #assert isinstance(data["brands"], list)
    #assert data["brands"], "The brands list is empty"
def test_put_To_all_brands_List():
    response = requests.put("https://automationexercise.com/api/brandsList")
    assert response.status_code == 200
    data = json.loads(response.text)
    assert data["responseCode"] == 405
    assert data["message"] == "This request method is not supported." 

def test_Post_to_search_product():
    params = {
        "search_product": "tops" #creating dictionary for the query parameters to be sent with the request
    }
    response = requests.post(
        "https://automationexercise.com/api/searchProduct",
        data=params,
        timeout=10,)
    assert response.status_code == 200
    
    #query parameters and headers for prepare fuc at the end of the request
     
    data = json.loads(response.text)     # turn text into a Python dictionary
    print(json.dumps(data, indent=2))    # pretty-print it so humans can read it
    
    category = data["products"][0]["category"] # print the name of the first product in the list
    assert category["category"] == "Tops"
    
    #assert "Tops" in category, f"Expected 'Tops' in category, but got '{category}'"
    # "Tops" in category failed because Python checks dictionary keys.
    # "category" is the key, and "Tops" is the value.
    # category["category"] gets the value so we can compare it to "Tops".
    
def test_post_to_searchProduct_withoutSearchproduct_parameter():
    response = requests.post("https://automationexercise.com/api/searchProduct")
    assert response.status_code == 200
        
    data = json.loads(response.text)
    assert data["responseCode"] == 400
    assert data ["message"] == "Bad request, search_product parameter is missing in POST request."

def test_post_to_verifyLogin_withValidCredentials():
    params = {
        "email": "s19@gmail.com",
        "password": "123"
    }
    
    response = requests.post("https://automationexercise.com/api/verifyLogin", data=params)
    
    data = json.loads(response.text)
    assert response.status_code == 200
    assert data["responseCode"] == 200
    assert data["message"] == "User exists!"

def test_post_toVerifyLogin_withoutEmailParameter():
    params = { "password" : "123"}
    response = requests.post("https://automationexercise.com/api/verifyLogin", data = params)
    
    data = json.loads(response.text)
    assert response.status_code == 200
    assert data["responseCode"] == 400
    assert data["message"] == "Bad request, email or password parameter is missing in POST request."
    
def test_delete_to_verifyLogin():
    
    response = requests.delete(" https://automationexercise.com/api/verifyLogin")
    assert response.status_code == 200
    
    data = json.loads(response.text)
    assert data["responseCode"] == 405
    assert data["message"] == "This request method is not supported."


def test_post_toVerify_login_withInvalidCredentials():
    params = {"email" : "wnjxden@gmail.com" , "password" : "123ew"}
    response = requests.post("https://automationexercise.com/api/verifyLogin", data = params)
    assert response.status_code == 200
        
    data = json.loads(response.text)
    assert data["responseCode"] == 404
    assert data["message"] == "User not found!"

def test_postToCreate_Register_userAccount():
    params = {
    "name": "Syeda",
    "email": "w199@gmail.com",
    "password": "123",
    "title": "Mr",
    "birth_date": "2",
    "birth_month": "4",
    "birth_year": "2001",
    "firstname": "Syeda",
    "lastname": "Mustari",
    "company": "abc",
    "address1": "www",
    "address2": "eee",
    "country": "United States",
    "zipcode": "22222",
    "state": "AL",
    "city": "xyz",
    "mobile_number": "26371565346"
}
    response = requests.post("https://automationexercise.com/api/createAccount", data = params)
    assert response.status_code == 200

    data = json.loads(response.text)
    assert data["responseCode"] == 201
    assert data["message"] == "User created!"

def test_deleteMethod_toDelete_UserAccount():
     params = {
            "email": "s19@gmail.com",
            "password": "123"
        }
     response = requests.delete("https://automationexercise.com/api/deleteAccount", data = params)
     assert response.status_code == 200
     
     data = json.loads(response.text)
     assert data["responseCode"] == 200
     assert data["message"] == "Account deleted!"
    
def test_updateUserAccount():
    params = {
    "name": "Syeda",
    "email": "z17@gmail.com",
    "password": "123",
    "title": "Mr",
    "birth_date": "2",
    "birth_month": "4",
    "birth_year": "2001",
    "firstname": "Syeda",
    "lastname": "Mustari",
    "company": "abc",
    "address1": "www",
    "address2": "eee",
    "country": "United States",
    "zipcode": "22222",
    "state": "AL",
    "city": "xyz",
    "mobile_number": "26371565346"
}
    response = requests.put("https://automationexercise.com/api/updateAccount", data = params)
    assert response.status_code == 200
         
    data = json.loads(response.text)
    assert data["responseCode"] == 200
    assert data["message"] == "User updated!"
    
def test_getUserDetailByemail():
    params = {"email": "z17@gmail.com"}
    response = requests.get("https://automationexercise.com/api/getUserDetailByEmail", params = params)
    assert response.status_code == 200
    
    
    data = json.loads(response.text)
    assert data["responseCode"] == 200
    assert data["user"]["email"] == params["email"]
    #assert data["message"] == "User Detail"
    
    
    

    
     
     
    
    
    
    
    
        
        
        
    
    
    
     
    
    
    
