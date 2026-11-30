
# SummonerScope — Development Log

## 11/20/2026

I started working on SummonerScope. So far, I've learned about `.env` files and how to load them.

In `main.py`, I am loading the `.env` file and using input to define the variables used in the API URL.

I used print statements to verify that I was successfully retrieving the information.

---

## 11/27/2026

### Objectives

Retrieve match history using the player's PUUID to obtain their 20 most recent ranked match IDs.

### Workflow

- Retrieve PUUID.
- Send Match-V5 API request.
- Retrieve list of match IDs.

### Reflection

Goal for today completed. I researched how to pass parameters into API requests, which was much easier than I thought.

I was able to successfully retrieve 20 games from my account and see their match IDs.

### TODO

- [x] Rename `match_data` to `match_ids` for clarity.

---

## 11/29/2026

### Objectives

Research and implement how to retrieve individual match data, build the API request, and return the data.

### Workflow

- Retrieve games.
- Pick a game.
- Return match details (KDA, champion, team).

### Player Statistics

The next step is to locate the PUUID of the entered account, verify it, and extract the player's statistics.

- Locate participants.
- Find the requested player through PUUID verification.
- Extract statistics.

### TODO

- [ ] Create functions and move them into a separate file.

- Created display stats function to print them into terminal.