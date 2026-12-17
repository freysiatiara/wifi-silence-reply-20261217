"""Print one reply that ends a group-chat argument."""

REPLY = (
    "Whoever types next changes the Wi-Fi password and only tells "
    "everyone who stopped typing. Silence gets the good internet."
)


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(REPLY + "\n")
    except OSError:
        pass
    print(REPLY)


if __name__ == "__main__":
    main()
