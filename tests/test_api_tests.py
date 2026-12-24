import requests
import json

def test_get_all_producets():
    #create the request and store the response in the response object
    response = requests.get(" https://automationexercise.com/api/productsList")

    #step 1: assert the status code 
    assert response.status_code == 200

    #step 2: open the package use the code below to move the data in a variable
    #response.text is the raw answer as plain text so we can see data if needed
    data = json.loads(response.text)
    print(data)
    #print(json.dumps(data, indent=2)) #indent = 2 makes the Json easy to read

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



   