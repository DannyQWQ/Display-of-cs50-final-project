# Guess the Number
#### Video Demo: https://www.youtube.com/watch?v=u2O12DQzEQc
#### Description:
This is a "Guess the Number" game created using Python, Flask, SQLite3, and HTML.

First, let's talk about the game logic. The server generates a four-digit number, where each digit is unique and ranges from 1 to 9 (e.g., 4598). The player then begins guessing the number. For example, if the player guesses 4129, the server will provide feedback in the form of 'A's and 'B's. An 'A' indicates that a digit is correct and in the correct position, while a 'B' means that a digit is correct but in the wrong position. In this example, the server would return 1A1B because the digit 4 is correct and in the right place, and the digit 9 is correct but in the wrong place.

The project consists of app.py, data.db, static/styles.css, and templates/game.html.

Next, let's look at app.py. In this file, Flask, random, and sqlite3 are imported. Flask is used to handle requests, manage sessions, and link to the front-end web page. The random module is used to generate the random number, and sqlite3 is used to interact with the SQLite database in Python. After setting up Flask, the first functions defined are get_db() and close_db(), which are responsible for connecting to and closing the connection to the database.

Then, there's the new_game function. This function clears all old data, including session data and entries in data.db, and generates a new four-digit number for the game.

Now, let's move on to the '/' route, which is handled by the index() function. If no question has been generated yet, it calls new_game() to start a new game; otherwise, it proceeds with the game logic. When a user submits a guess via the web interface, the server checks if the input is valid. If the input isn't what the server expects, it ignores it without interrupting the game, allowing the user to continue playing. If the input is valid, the server counts the number of 'A's and 'B's, then inserts the result into the data.db database with a command like "INSERT INTO his (tries, a, b) VALUES (?, ?, ?)", (tries, a, b)". The his table in data.db stores the game history.

If the user correctly guesses the number (i.e., 4 'A's), the server sets the variable guess to 't', indicating a correct guess. Otherwise, guess is set to 'f'.

Lastly, there's the /new_game route. This simply calls the new_game() function and then redirects the user to '/'.

As for game.html, its style is defined in static/styles.css. The most crucial part of this HTML file is the for and if statements embedded within it. If guess equals 'f', the input form is displayed for the user to make another guess. If guess equals 't', a congratulatory message is shown instead. Below this, there's a "Previous Attempts" section, where all the previous guesses are displayed, allowing the user to review their attempts. There's also a "New Game" button that generates a new question and clears all session data.





