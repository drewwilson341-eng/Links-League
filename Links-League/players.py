from dataclasses import dataclass
from uuid import uuid4


@dataclass
class Player:
    player_id: str
    first_name: str
    last_name: str
    handicap: float


def create_player() -> Player | None:
    first_name = input("Enter your first name: ").strip()
    last_name = input("Enter your last name: ").strip()

    if not first_name or not last_name:
        print("Names can not be empty")
        return None

    try:
        handicap = float(input("Enter your Handicap: "))
    except ValueError:
        print("Please enter a valid number.")
        return None

    player = Player(
        player_id=str(uuid4()),
        first_name=first_name,
        last_name=last_name,
        handicap=handicap
    )

    return player


def view_players(players: list[Player]) -> None:
    if not players:
        print("There are no current players")
        return

    for player in players:
        print(f"\nName: {player.first_name} {player.last_name}")
        print(f"ID: {player.player_id[-4:]}")
        print(f"Handicap: {player.handicap}")
        print("-" * 30)


def delete_player(players: list[Player]) -> None:
    if not players:
        print("There are no current players")
        return

    view_players(players)

    player_id = input("Enter ID of player you want to remove. ")
    if not player_id:
        print("Player ID can not be empty. ")

    for player in players:
        if player.player_id[-4:] == player_id:
            players.remove(player)
            print("Player has been successfully removed. ")
            return

    print("Player not found. ")


def edit_player(players: list[Player]) -> None:
    if not players:
        print("There are no current players")
        return

    view_players(players)

    player_id = input("Please enter last four of the player ID. ")

    if not player_id:
        print("ID can not be empty. ")
        return

    for player in players:
        if player.player_id[-4:] == player_id:

            new_first_name = input("Please enter new first name: ")
            new_last_name = input("Please enter new last name: ")
            try:
                new_handicap = float(input("Please enter new handicap: "))
            except ValueError:
                print("Handicap can not be empty")
                return

            if not new_first_name or not new_last_name:
                print("First, Last, or Handicap can not be empty. ")

            player.first_name = new_first_name
            player.last_name = new_last_name
            player.handicap = new_handicap

            print("Player has been updated! ")
            return
        print("Player not found. ")
