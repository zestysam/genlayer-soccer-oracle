# v0.2.16
# { "Depends": "py-genlayer:1jb45aa8ynh2a9c9xn3b7qqh8sm5q93hwfp7jqmwsfhh8jpz09h6" }

from genlayer import *

class SoccerScoreOracle(gl.Contract):
    latest_match: str
    home_team: str
    away_team: str
    home_score: str
    away_score: str
    match_status: str

    def __init__(self):
        self.latest_match = "No match fetched yet"
        self.home_team = ""
        self.away_team = ""
        self.home_score = "0"
        self.away_score = "0"
        self.match_status = "unknown"

    @gl.public.view
    def get_latest_match(self) -> str:
        return self.latest_match

    @gl.public.view
    def get_score(self) -> str:
        return f"{self.home_team} {self.home_score} - {self.away_score} {self.away_team}"

    @gl.public.view
    def get_status(self) -> str:
        return self.match_status

    @gl.public.view
    def get_all(self) -> str:
        return f"{self.home_team} vs {self.away_team} | Score: {self.home_score}-{self.away_score} | Status: {self.match_status}"

    @gl.public.write
    def update_scores(self) -> None:
        url = "https://site.api.espn.com/apis/site/v2/sports/soccer/usa.1/scoreboard"

        def fetch() -> str:
            return gl.get_webpage(url, mode="text")

        raw = gl.eq_principle_strict_eq(fetch)
        data = gl.extract_json(raw)

        events = data.get("events", [])
        if len(events) == 0:
            self.latest_match = "No matches today"
            return

        event = events[0]
        competition = event["competitions"][0]
        competitors = competition["competitors"]

        home = competitors[0]
        away = competitors[1]

        self.home_team = home["team"]["displayName"]
        self.away_team = away["team"]["displayName"]
        self.home_score = home.get("score", "0")
        self.away_score = away.get("score", "0")
        self.match_status = event["status"]["type"]["description"]
        self.latest_match = event.get("name", "MLS Match")
