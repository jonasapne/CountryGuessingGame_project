# **The CountryGame**
Hello, this is my Country Guessing Game  
It is based on **https://worldle.teuteuf.fr/**  

It is a text-based guessing game where you have 6 attempts to identify a randomly selected country based on distance and direction clues. The distance is measured from and to the countries centroid.  

There are tree difficulties, **Easy**, **Medium** and **Hard**. Containing 50, 120 and 193 countries based on population.

If you guess correctly, you get a bonus round to see if you can name the country's capital. 

**For now** it is only text-based. To start the game, run `game.py`.  


Good luck and have fun! 


# **Info**

## **Data**

I had to change the name of some of the countries in some of the documents so they would match.  
Like: **Russian Federation** -> **Russia**

*Chosen countries:*  
`https://en.wikipedia.org/wiki/List_of_sovereign_states`  

I got ChatGPT to make the list, from the wikipedia page, into the "un_countries_193.csv" under Data.

*Centroids:*  
`https://github.com/gavinr/world-countries-centroids`  

I used the "countries.csv" file from this page on GitHub to get the centroids for the countries.

*Capitals and population:*  
`https://gist.github.com/alex4321/0a2da1d87205a6c29f0d4235e9523565`  

I used this "world_population.csv" for the population and capitals of the different countries.

## **Code:** 

### change_dataset.py   

Takes all the needed data from the different datasets and merges them together to 3 slightly different
difficulty datasets under the "Difficulties" folder.  

`easy_countries.csv` -> 50 most populated countries  
`medium_countries.csv` -> 120 most populated countries  
`hard_countries.csv` -> all UN "approved" countries (193)

### solver.py

Includes all the functions needed to run the `game.py` loop

### game.py

Includes the game loop, taking user input and running calculations to see how far away the user is from the mystery country.
It prints the distance, direction, guesses left, and whether you're correct. It includes a bonus round if you're correct,
where you guess the capital of the mystery country.

### Test_solver.py

pytest tests of the `solver.py` functions

### Test_Change_dataset.py

pytest tests of the `change_dataset.py` functions  

