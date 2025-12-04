# Internship coding challenge

Apologies for the wait. I saw your email from yesterday this morning and could not get started until late into the night as I had to complete a great deal of work for my classes. Finals season sure is something.

Anyways,

**I chose the backend focus track, and went with the Star Wars API**. As for my tech stack for the project, I just went with Python and used FastAPI and Requests. I ran the project through venv.

My program  removes unused fields in the json and sorts the page you are on by the names of its items or by some other custom key. It took about 2 hours at a very relaxed pace.

I intended to have it collect all the pages, sort every result, and then repaginate it so that things are properly sorted out based on every element of every page, not just the current one, but as you can guess the performance from doing many api calls to grab every page on fetch to a collections page was not very good.  I suppose in hindsight I could cache the collection pages upon launching the program but I think at this point that is something to keep in mind for a future project where the API I am fetching from is also as small as SWAPI is.

## Directions

After opening the project in venv, you can launch the program with ``fastapi dev main.py``. 

There are a total of 5 sections: 
* People
* Planets
* Starships
* Vehicles
* Films

You can either look at a section itself and all of its contents, or look at a specific item of that section.

If you choose to look at the section itself, you can choose what to sort the page by (name by default) and what page you wish to view (first by default).

Here are some examples of how to do all this via curl ( I will be using people as our reference section, all others work the same, just replace the word people with your desired section):

### View the collection of people 
`curl "http://127.0.0.1:8000/people/"`
### View a specific person
You put the integer id of the person afterward, like so:

`curl "http://127.0.0.1:8000/people/YOURIDHERE"`

### Sort by custom key

`curl "http://127.0.0.1:8000/people/?key=YOURKEYHERE"`

### See specific page in collection
The page must also be an integer.

`curl "http://127.0.0.1:8000/people/?page=YOURPAGEHERE"`