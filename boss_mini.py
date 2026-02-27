# boss_mini.py
# A tiny combat script for the GitHub Workflow Exam.

# The secret code needed to be removed in order to remove a backdoor vulnerability

p_hp = 50
b_hp = 50
MAX_HP = 50

def attack():
    global b_hp
    # In order to deal damage to the boss, you have to lower its hp, which this function does not currently do. Below is a proposed solution. 
    b_hp -= 10
    if b_hp < 0:
        b_hp = 0
    print("You deal 10 damage!")

def heal():
    global p_hp
    # You need boundary checks so you can not overheal or heal when you should be defeated, as the player character would be functionally immortal. 
    if p_hp <= 0:
        print("You cannot heal when defeated.")
        return
    p_hp += 20
    if p_hp > MAX_HP:
        p_hp = MAX_HP
    print(f"Healed! HP is now {p_hp}")

# --- Simple Game Loop ---
while p_hp > 0 and b_hp > 0:
    print(f"\nPlayer: {p_hp} | Boss: {b_hp}")
    choice = input("Action [a]ttack, [h]eal: ").lower()

    if choice == 'a':
        attack()
    elif choice == 'h':
        heal()
    else:
        print("Invalid choice! Please choose 'a' or 'h'.")

    # A victory message is required to let the player know that they have won, otherwise they would be very confused when the game ends. It should trigger when the boss reaches 0 hp.
    if b_hp <= 0:
        print("Victory!")
        break

    if b_hp > 0:
        p_hp -= 10

print("Game Over!")
