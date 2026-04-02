from Python07.backup.ex0.CreatureCard import CreatureCard


def main() -> None:
    print("=== DataDeck Card Foundation ===\n")

    print("Testing Abstract Base Class Design:\n")

    # Create a sample creature
    dragon = CreatureCard(
        "Fire Dragon", cost=5, rarity="Legendary", attack=7, health=5
    )

    print("CreatureCard Details:")
    print(dragon.get_card_info(), "\n")

    # Test playing with enough mana
    available_mana = 6
    print(f"Attempting to play Fire Dragon with {available_mana} mana:")
    print(f"Is playable? {dragon.is_playable(available_mana)}")
    print(f"Play outcome: {dragon.play({})}\n")

    # Test attack behavior
    target = "Goblin Warrior"
    print(f"Fire Dragon attacks {target}:")
    print(f"Result: {dragon.attack_target(target)}\n")

    # Test playing with insufficient mana
    available_mana = 3
    print(f"Testing with insufficient mana ({available_mana}):")
    print(f"Is playable? {dragon.is_playable(available_mana)}\n")

    print("Abstract class pattern demonstration complete!")


if __name__ == "__main__":
    main()
