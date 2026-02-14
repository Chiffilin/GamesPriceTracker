from app.infrastructure.parsers.steam.client import SteamClient
from app.infrastructure.parsers.steam.parser import SteamParser


def main() -> None:
    client = SteamClient(country="UA", currency="UAH")
    parser = SteamParser(client)

    game = parser.parse_single(2734270)

    print("-" * 40)
    print(game)


if __name__ == "__main__":
    main()
