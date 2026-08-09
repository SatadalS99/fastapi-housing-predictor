How to Run Your Project:

Once you have saved all three files in your housing-api folder, 
open the Terminal in VS Code 
(Go to the top menu: Terminal > New Terminal) and follow these exact steps:

1.Install the required libraries:
Run this command in the terminal and press Enter to install the tools listed in your text file:

pip install -r requirements.txt

2.Train the model:
Run this command to execute your training script:
python train_model.py

(Wait for it to print "Model trained and saved successfully!". 
You will see a new file called housing_model.pkl appear in your folder.)

3.Start the RESTful API server:
Run this command to start your API:

uvicorn main:app --reload
(Leave the terminal open and running. Your API is now live!)


4. How to run that

## Great News: Your Server is Working Perfectly!

Seeing that `{"detail":"Not Found"}` and the red `404` errors in your terminal might look like a failure, but it actually means you did everything exactly right.
Your API is alive and listening!

Here is why you are seeing that message and how to actually test your model.

### Why You Got a "Not Found" Error

When you type `127.0.0.1:8000` into your standard web browser, 
the browser automatically sends a **GET request** asking for a "homepage" at the root path (`/`).

However, if you look at your `main.py` code, we never built a homepage. 
We only built a single **POST request** endpoint specifically at the path `/predict`. Because the server looked for a `/` page and couldn't find one, it correctly replied with a 404 Not Found.

### How to Test Your API Properly

You cannot test a `POST` request (sending data to the server) by just typing a URL into a normal browser search bar. 
Instead, FastAPI provides a built-in interactive dashboard specifically for testing.

1. **Go to the Docs:** In your web browser, change the URL to exactly this:
**`[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)`**
2. **Find Your Endpoint:** You will see a beautiful dashboard (Swagger UI) with a green bar labeled **`POST /predict`**. Click on it to expand it.
3. **Try It Out:** Click the **"Try it out"** button in the top right corner of that expanded box.
4. **Send the Data:** You will see a text box pre-filled with sample JSON data (like `MedInc`, `HouseAge`, etc.). Scroll down just a bit and click the big blue **"Execute"** button.

Once you hit Execute, your browser will send that JSON data to your Python server, your machine learning model will run the calculation, and you will see the predicted house price pop up on your screen!

5. Now how to test that

1. Locate the Request Body
When you click "Try it out", a text box will unlock containing a JSON dictionary. 
It will look something like this:

JSON
{
  "MedInc": 0,
  "HouseAge": 0,
  "AveRooms": 0,
  "AveBedrms": 0,
  "Population": 0,
  "AveOccup": 0,
  "Latitude": 0,
  "Longitude": 0
}
These are the exact eight features your Random Forest model requires to make a prediction.

2. Enter Fake Data
Change those 0 values to realistic numbers. For example, you can pretend you are valuing a house with these stats:

"MedInc": 8.3,
"HouseAge": 41.0,
"AveRooms": 6.9,
"AveBedrms": 1.0,
"Population": 322.0,
"AveOccup": 2.5,
"Latitude": 37.88,
"Longitude": -122.23

3. Hit Execute
When you click the big blue Execute button, 
your browser packages up that JSON data and fires it at your Python terminal.

4. Check the Response
Scroll down slightly to the Server response section. Look for the Response body. 
You should see the API reply with something like this:

JSON
{
  "predicted_house_value_in_100k": 4.52,
  "status": "success"
}
Congratulations! 
You have just successfully taken a machine learning model out of a standard training script 
and deployed it as a fully functional, stateless web service!