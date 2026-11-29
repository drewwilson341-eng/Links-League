from dataclasses import dataclass, field
from uuid import uuid4
from players import Player
import players as player_module


@dataclass
class League:
    league_id: str
    name: str
    players: list[Player] = field(default_factory=list)


def create_league() -> League | None:
    name = input("League name: ").strip()

    if not name:
        print("League name cannot be empty.")
        return None

    league = League(
        league_id=str(uuid4()),
        name=name
    )

    return league


def view_leagues(leagues: list[League]) -> None:
    if not leagues:
        print("No leagues have been created.")
        return

    for league in leagues:
        print(f"\nName: {league.name}")
        print(f"ID: {league.league_id[-4:]}")
        print("-" * 30)


def delete_league(leagues: list[League]):
    # Checks if leagues list is empty
    if not leagues:
        print("No leagues have been created")

    # loops through the leagues list and prints them
    view_leagues(leagues)

    league_ID = input("Enter league ID to delete. ").strip()

    # loops through list and if the entered id = any league ids then removes that object from the list
    for league in leagues:
        if league_ID == league.league_id[-4:]:
            leagues.remove(league)
            print(f"{league_ID} has been deleted")
            return

    print("League not found. ")


def edit_league(leagues: list[League]) -> None:
    if not leagues:
        print("No leagues have been created")
        return

    # loops through the leagues list and prints them
    view_leagues(leagues)

    league_ID = input("Enter league ID to edit. ").strip()

    # loops through list and if the entered id = any league ids then change league name
    for league in leagues:
        if league_ID == league.league_id[-4:]:
            new_name = input("Enter new name: ")

            if not new_name:
                print("Name can not be empty. ")
                return

            league.name = new_name
            print(f"League name has been changed to {new_name} ")
            return

    print("League not found. ")


def add_player_to_league(leagues: list[League], players: list[Player]) -> None:
    if not leagues:
        print("No leagues have been created")
        return

    view_leagues(leagues)

    league_id = input("Please enter last four League ID: ").strip()

    if not league_id:
        print("League ID can not be empty.")
        return

    for league in leagues:
        if league.league_id[-4:] == league_id:

            if not players:
                print("There are no players available.")
                return

            print("-" * 30)
            player_module.view_players(players)

            player_id = input("Please enter last four of player ID: ")

            if not player_id:
                print("Player ID cannot be empty. ")
                return

            for existing_player in league.players:
                if existing_player.player_id[-4:] == player_id:
                    print("This player is already added to this league.")
                    return

            for player in players:
                if player.player_id[-4:] == player_id:
                    league.players.append(player)
                    print("Player added!")
                    return

            print("Player not found. ")
            return

        print("League not found. ")


def remove_player_from_league(leagues: list[League]) -> None:
    if not leagues:
        print("No leagues have been created.")
        return

    view_leagues(leagues)

    league_id = input("Please enter last four of league ID: ").strip()

    if not league_id:
        print("ID cannot be empty.")
        return

    for league in leagues:
        if league.league_id[-4:] == league_id:

            if not league.players:
                print("No players are in this league.")
                return

            player_module.view_players(league.players)

            remove_player_id = input(
                "Please enter last four of player ID to remove: "
            ).strip()

            if not remove_player_id:
                print("Player ID cannot be empty.")
                return

            for player in league.players:
                if player.player_id[-4:] == remove_player_id:
                    league.players.remove(player)
                    print("Player has been removed!")
                    return

            print("Player is not in this league.")
            return

    print("League not found.")


def view_league_roster(leagues: list[League]) -> None:
    if not leagues:
        print("No leagues are currently created.")
        return

    view_leagues(leagues)

    league_to_view = input("Enter last four ID of league: ").strip()

    if not league_to_view:
        print("ID cannot be empty.")
        return

    for league in leagues:
        if league.league_id[-4:] == league_to_view:

            if not league.players:
                print("No players are in this league.")
                return

            player_module.view_players(league.players)
            return

    print("League not found.")
