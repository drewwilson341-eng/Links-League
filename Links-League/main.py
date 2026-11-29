import leagues
import players


def main() -> None:
    league_list = []
    player_list = []

    while True:
        print("\n--- LINKS LEAGUE ---")
        print("1. Create League")
        print("2. View Leagues")
        print("3. Delete League")
        print("4. Edit League")
        print("5. Create Player")
        print("6. View Players")
        print("7. Delete Player")
        print("8. Edit Player")
        print("9. Add Player to League")
        print("10. Remove Player to League")
        print("11. View League Players")
        print("20. Exit")

        choice = input("Choose an option: ").strip()

        match choice:
            case "1":
                league = leagues.create_league()

                if league is not None:
                    league_list.append(league)
                    print("League created successfully!")

            case "2":
                leagues.view_leagues(league_list)

            case "3":
                leagues.delete_league(league_list)

            case "4":
                leagues.edit_league(league_list)

            case "5":
                player = players.create_player()

                if player is not None:
                    player_list.append(player)
                    print("Player created successfully! ")

            case "6":
                players.view_players(player_list)

            case "7":
                players.delete_player(player_list)

            case "8":
                players.edit_player(player_list)

            case "9":
                leagues.add_player_to_league(league_list, player_list)

            case "10":
                leagues.remove_player_from_league(league_list)

            case "11":
                leagues.view_league_roster(league_list)

            case "20" | "exit":
                print("Goodbye!")
                break

            case _:
                print("Invalid option.")


if __name__ == "__main__":
    main()
