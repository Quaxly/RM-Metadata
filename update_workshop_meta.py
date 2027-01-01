import os
import requests
import datetime
import json
from typing import List, Union

class PublishedFile:
    def __init__(self, map_link: str) -> None:

        if "STEAM_API_KEY" not in os.environ:
            raise ValueError("Missing Steam API Key!")

        self.map_link = map_link
        self.id = map_link.split("id=").pop().split("&")[0];

        self.data = self._workshop_file_info(self.id, os.getenv("STEAM_API_KEY"))

        self.make_badge("Subscribers", self.get_subscriptions(), "brightgreen", True)
        self.make_badge("Favorites", self.get_favorited(), "gold", True)

    def _workshop_file_info(self, id: str, key: str) -> dict:
        url = f"https://api.steampowered.com/IPublishedFileService/GetDetails/v1/?publishedfileids[0]={id}&key={key.strip()}"
        print(url)
        data = self._send_request(url)
        
        if len(data) == 0:
            raise ValueError("Error retrieving workshop data!")
        data = data["response"]["publishedfiledetails"][0]
        if (data["result"] != 1):
            raise ValueError("Response body was empty!")
        return data

    def make_badge(self, title: str, value: str, color: str, numberValue: bool) -> None:
        path = f"badges/{self.get_formatted_title()}_{title}.json"
        if (numberValue):
            data = {
                "schemaVersion": 1,
                "label": title,
                "message": f"{value:,}",
                "color": color,
                }
        else:
            data = {
                "schemaVersion": 1,
                "label": title,
                "message": value,
                "color": color,
                }
        
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_title(self) -> str:
        return self.data["title"]

    def get_formatted_title(self) -> str:
        data = self.data["title"]
        return str.replace(data, " ", "_")

    def get_subscriptions(self) -> int:
        return self.data["subscriptions"]

    def get_favorited(self) -> int:
        return self.data["favorited"]

    @staticmethod
    def _send_request(url:str) -> dict:
        response = requests.get(url, headers={'User-Agent': 'RM-Metadata', 'Accept': 'application/json'})
        if response.status_code != 200:
            return {}
        
        data = response.json()
        return data

def main() -> int:

    rain_meadow = PublishedFile("id=3388224007")

    return 0

if (__name__ == "__main__"):
    main()