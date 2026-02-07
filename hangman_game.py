"""
HANGMAN GAME - ENHANCED VERSION
A complete command-line hangman game for Windows terminal
Features 100+ words across multiple domains with varied patterns
Uses only Python standard library - no external dependencies required
"""

import random
import os

# ============================================================================
# EXPANDED WORD LIST - 100+ words across multiple domains
# ============================================================================

# Technology & Programming (20 words)
TECH_WORDS = [
    "algorithm", "database", "encryption", "firewall", "javascript",
    "framework", "repository", "debugging", "compiler", "software",
    "hardware", "interface", "network", "protocol", "bandwidth",
    "cryptocurrency", "blockchain", "cybersecurity", "automation", "virtualization"
]

# Animals (20 words)
ANIMAL_WORDS = [
    "elephant", "giraffe", "penguin", "dolphin", "kangaroo",
    "chimpanzee", "rhinoceros", "butterfly", "octopus", "crocodile",
    "flamingo", "leopard", "cheetah", "hedgehog", "platypus",
    "mongoose", "seahorse", "pelican", "walrus", "armadillo"
]

# Geography & Places (20 words)
GEOGRAPHY_WORDS = [
    "mountain", "volcano", "glacier", "peninsula", "archipelago",
    "desert", "rainforest", "canyon", "waterfall", "plateau",
    "tundra", "savanna", "oasis", "fjord", "valley",
    "island", "lagoon", "prairie", "swamp", "continent"
]

# Science & Nature (20 words)
SCIENCE_WORDS = [
    "astronomy", "biology", "chemistry", "physics", "gravity",
    "molecule", "electron", "nucleus", "photosynthesis", "ecosystem",
    "evolution", "genetics", "organism", "mineral", "velocity",
    "temperature", "atmosphere", "earthquake", "typhoon", "metamorphosis"
]

# Food & Cuisine (20 words)
FOOD_WORDS = [
    "chocolate", "spaghetti", "sandwich", "hamburger", "pizza",
    "croissant", "avocado", "broccoli", "strawberry", "pineapple",
    "cinnamon", "vanilla", "blueberry", "asparagus", "jalapeño",
    "mushroom", "coconut", "lasagna", "tiramisu", "burrito"
]

# Sports & Activities (20 words)
SPORTS_WORDS = [
    "basketball", "volleyball", "swimming", "gymnastics", "marathon",
    "badminton", "wrestling", "archery", "skateboarding", "surfing",
    "karate", "judo", "cycling", "fencing", "cricket",
    "snowboarding", "bowling", "billiards", "triathlon", "parkour"
]

# Music & Arts (15 words)
ARTS_WORDS = [
    "guitar", "piano", "violin", "saxophone", "trumpet",
    "orchestra", "symphony", "harmony", "rhythm", "melody",
    "sculpture", "painting", "drawing", "photography", "graffiti"
]

# Occupations (15 words)
OCCUPATION_WORDS = [
    "architect", "engineer", "scientist", "journalist", "photographer",
    "carpenter", "electrician", "plumber", "detective", "astronaut",
    "veterinarian", "librarian", "pharmacist", "surgeon", "mechanic"
]

# Objects & Items (15 words)
OBJECT_WORDS = [
    "umbrella", "telescope", "microphone", "headphones", "binoculars",
    "keyboard", "backpack", "calculator", "compass", "thermometer",
    "scissors", "envelope", "parachute", "trampoline", "skateboard"
]

# Abstract Concepts (10 words)
ABSTRACT_WORDS = [
    "freedom", "justice", "wisdom", "courage", "patience",
    "creativity", "harmony", "mystery", "adventure", "happiness"
]

# Combine all word lists into one master list
WORD_LIST = (
    TECH_WORDS + ANIMAL_WORDS + GEOGRAPHY_WORDS + SCIENCE_WORDS +
    FOOD_WORDS + SPORTS_WORDS + ARTS_WORDS + OCCUPATION_WORDS +
    OBJECT_WORDS + ABSTRACT_WORDS
)

# ============================================================================
# HANGMAN ASCII ART - Shows visual progress of wrong guesses
# ============================================================================
HANGMAN_STAGES = [
    # Stage 0 - No wrong guesses
    """
       --------
       |      |
       |      
       |     
       |      
       |     
    -------
    """,
    # Stage 1 - Head
    """
       --------
       |      |
       |      O
       |     
       |      
       |     
    -------
    """,
    # Stage 2 - Body
    """
       --------
       |      |
       |      O
       |      |
       |      
       |     
    -------
    """,
    # Stage 3 - Left arm
    """
       --------
       |      |
       |      O
       |     /|
       |      
       |     
    -------
    """,
    # Stage 4 - Right arm
    """
       --------
       |      |
       |      O
       |     /|\\
       |      
       |     
    -------
    """,
    # Stage 5 - Left leg
    """
       --------
       |      |
       |      O
       |     /|\\
       |     / 
       |     
    -------
    """,
    # Stage 6 - Right leg (Game Over)
    """
       --------
       |      |
       |      O
       |     /|\\
       |     / \\
       |     
    -------
    """
]

# ============================================================================
# FUNCTION: Clear the terminal screen
# ============================================================================
def clear_screen():
    """
    Clears the terminal screen for better visual presentation.
    Uses 'cls' command for Windows.
    """
    os.system('cls' if os.name == 'nt' else 'clear')

# ============================================================================
# FUNCTION: Select a random word from the word list
# ============================================================================
def get_random_word():
    """
    Selects and returns a random word from WORD_LIST.
    Converts to uppercase for consistent gameplay.
    """
    return random.choice(WORD_LIST).upper()

# ============================================================================
# FUNCTION: Get word category (for hint display)
# ============================================================================
def get_word_category(word):
    """
    Determines which category a word belongs to.
    Used to provide hints to the player.
    
    Parameters:
        word (str): The secret word
    
    Returns:
        str: Category name
    """
    word_lower = word.lower()
    
    if word_lower in TECH_WORDS:
        return "Technology/Programming"
    elif word_lower in ANIMAL_WORDS:
        return "Animals"
    elif word_lower in GEOGRAPHY_WORDS:
        return "Geography/Places"
    elif word_lower in SCIENCE_WORDS:
        return "Science/Nature"
    elif word_lower in FOOD_WORDS:
        return "Food/Cuisine"
    elif word_lower in SPORTS_WORDS:
        return "Sports/Activities"
    elif word_lower in ARTS_WORDS:
        return "Music/Arts"
    elif word_lower in OCCUPATION_WORDS:
        return "Occupations"
    elif word_lower in OBJECT_WORDS:
        return "Objects/Items"
    elif word_lower in ABSTRACT_WORDS:
        return "Abstract Concepts"
    else:
        return "General"

# ============================================================================
# FUNCTION: Display the current game state
# ============================================================================
def display_game_state(wrong_guesses, guessed_letters, word_progress, secret_word, show_category=True):
    """
    Displays the complete game interface including:
    - Hangman ASCII art
    - Word progress with blanks
    - Category hint
    - Guessed letters
    - Remaining attempts
    
    Parameters:
        wrong_guesses (int): Number of incorrect guesses made
        guessed_letters (set): All letters guessed so far
        word_progress (str): Current state of word (with underscores)
        secret_word (str): The word to guess
        show_category (bool): Whether to show word category hint
    """
    clear_screen()
    
    print("=" * 60)
    print("          WELCOME TO HANGMAN GAME - ENHANCED EDITION")
    print("=" * 60)
    
    # Display hangman drawing based on wrong guesses
    print(HANGMAN_STAGES[wrong_guesses])
    
    # Display category hint
    if show_category:
        category = get_word_category(secret_word)
        print(f"Category: {category}")
        print(f"Word Length: {len(secret_word)} letters")
    
    # Display word progress with spaces between letters
    print("\nWord: " + " ".join(word_progress))
    print("-" * 60)
    
    # Display guessed letters (sorted for readability)
    if guessed_letters:
        # Separate correct and wrong guesses
        correct_guesses = [letter for letter in sorted(guessed_letters) if letter in secret_word]
        wrong_letter_guesses = [letter for letter in sorted(guessed_letters) if letter not in secret_word]
        
        if correct_guesses:
            print(f"✓ Correct Letters: {' '.join(correct_guesses)}")
        if wrong_letter_guesses:
            print(f"✗ Wrong Letters: {' '.join(wrong_letter_guesses)}")
    else:
        print("Guessed Letters: None yet")
    
    # Display remaining attempts
    remaining = 6 - wrong_guesses
    print(f"\nRemaining Attempts: {remaining}/6")
    print("=" * 60)

# ============================================================================
# FUNCTION: Get valid input from player
# ============================================================================
def get_player_guess(guessed_letters):
    """
    Gets a valid letter guess from the player.
    Validates input to ensure:
    - Only single character
    - Only alphabetic characters
    - Letter hasn't been guessed before
    
    Parameters:
        guessed_letters (set): Letters already guessed
    
    Returns:
        str: Valid uppercase letter
    """
    while True:
        guess = input("\nEnter a letter: ").strip().upper()
        
        # Check if input is empty
        if not guess:
            print("❌ Please enter a letter!")
            continue
        
        # Check if input is a single character
        if len(guess) != 1:
            print("❌ Please enter only ONE letter at a time!")
            continue
        
        # Check if input is alphabetic
        if not guess.isalpha():
            print("❌ Please enter only LETTERS (A-Z). No numbers or symbols!")
            continue
        
        # Check if letter was already guessed
        if guess in guessed_letters:
            print(f"❌ You already guessed '{guess}'. Try a different letter!")
            continue
        
        # Valid input - return it
        return guess

# ============================================================================
# FUNCTION: Get word progress (showing guessed letters and blanks)
# ============================================================================
def get_word_progress(secret_word, guessed_letters):
    """
    Creates the current progress display of the word.
    Shows guessed letters in their positions and '_' for unknown letters.
    
    Parameters:
        secret_word (str): The word to guess
        guessed_letters (set): Letters guessed so far
    
    Returns:
        str: Word progress (e.g., "P_TH_N")
    """
    progress = ""
    for letter in secret_word:
        if letter in guessed_letters:
            progress += letter
        else:
            progress += "_"
    return progress

# ============================================================================
# FUNCTION: Display game statistics
# ============================================================================
def display_statistics(guessed_letters, secret_word, won):
    """
    Displays end-game statistics.
    
    Parameters:
        guessed_letters (set): All letters guessed
        secret_word (str): The word that was being guessed
        won (bool): Whether the player won or lost
    """
    print("\n" + "-" * 60)
    print("GAME STATISTICS:")
    print("-" * 60)
    print(f"Total guesses made: {len(guessed_letters)}")
    
    correct = sum(1 for letter in guessed_letters if letter in secret_word)
    wrong = len(guessed_letters) - correct
    
    print(f"Correct guesses: {correct}")
    print(f"Wrong guesses: {wrong}")
    
    if won and len(guessed_letters) > 0:
        accuracy = (correct / len(guessed_letters)) * 100
        print(f"Accuracy: {accuracy:.1f}%")
    
    print("-" * 60)

# ============================================================================
# FUNCTION: Main game logic
# ============================================================================
def play_hangman():
    """
    Main game function that runs a single game of Hangman.
    Handles all game logic including win/lose conditions.
    
    Returns:
        None
    """
    # Initialize game variables
    secret_word = get_random_word()
    guessed_letters = set()
    wrong_guesses = 0
    max_wrong_guesses = 6
    
    # Game loop - continues until win or lose
    while wrong_guesses < max_wrong_guesses:
        # Get current word progress
        word_progress = get_word_progress(secret_word, guessed_letters)
        
        # Display current game state
        display_game_state(wrong_guesses, guessed_letters, word_progress, secret_word)
        
        # Check for win condition
        if "_" not in word_progress:
            print("\n" + "=" * 60)
            print("🎉 CONGRATULATIONS! YOU WON! 🎉")
            print(f"The word was: {secret_word}")
            print(f"Category: {get_word_category(secret_word)}")
            print("=" * 60)
            display_statistics(guessed_letters, secret_word, True)
            return
        
        # Get player's guess
        guess = get_player_guess(guessed_letters)
        guessed_letters.add(guess)
        
        # Check if guess is correct
        if guess in secret_word:
            # Count how many times the letter appears
            count = secret_word.count(guess)
            if count > 1:
                print(f"✓ Excellent! '{guess}' appears {count} times in the word!")
            else:
                print(f"✓ Good guess! '{guess}' is in the word!")
            input("Press Enter to continue...")
        else:
            wrong_guesses += 1
            print(f"✗ Sorry! '{guess}' is not in the word.")
            input("Press Enter to continue...")
    
    # Player lost - show final state and reveal word
    word_progress = get_word_progress(secret_word, guessed_letters)
    display_game_state(wrong_guesses, guessed_letters, word_progress, secret_word)
    
    print("\n" + "=" * 60)
    print("💀 GAME OVER! YOU LOST! 💀")
    print(f"The word was: {secret_word}")
    print(f"Category: {get_word_category(secret_word)}")
    print("=" * 60)
    display_statistics(guessed_letters, secret_word, False)

# ============================================================================
# FUNCTION: Ask if player wants to play again
# ============================================================================
def play_again():
    """
    Asks the player if they want to play another game.
    Validates input to accept only Y or N.
    
    Returns:
        bool: True if player wants to play again, False otherwise
    """
    while True:
        choice = input("\nDo you want to play again? (Y/N): ").strip().upper()
        
        if choice == 'Y':
            return True
        elif choice == 'N':
            return False
        else:
            print("❌ Please enter Y for Yes or N for No.")

# ============================================================================
# FUNCTION: Display welcome screen with game info
# ============================================================================
def show_welcome_screen():
    """
    Displays the welcome screen with game rules and word statistics.
    """
    clear_screen()
    
    print("=" * 60)
    print("          WELCOME TO HANGMAN - ENHANCED EDITION!")
    print("=" * 60)
    print("\n📚 WORD DATABASE:")
    print(f"   • Total words available: {len(WORD_LIST)}")
    print(f"   • Technology/Programming: {len(TECH_WORDS)} words")
    print(f"   • Animals: {len(ANIMAL_WORDS)} words")
    print(f"   • Geography/Places: {len(GEOGRAPHY_WORDS)} words")
    print(f"   • Science/Nature: {len(SCIENCE_WORDS)} words")
    print(f"   • Food/Cuisine: {len(FOOD_WORDS)} words")
    print(f"   • Sports/Activities: {len(SPORTS_WORDS)} words")
    print(f"   • Music/Arts: {len(ARTS_WORDS)} words")
    print(f"   • Occupations: {len(OCCUPATION_WORDS)} words")
    print(f"   • Objects/Items: {len(OBJECT_WORDS)} words")
    print(f"   • Abstract Concepts: {len(ABSTRACT_WORDS)} words")
    
    print("\n🎮 GAME RULES:")
    print("   • Guess the hidden word one letter at a time")
    print("   • You have 6 wrong guesses before game over")
    print("   • Only single letters (A-Z) are allowed")
    print("   • Category hints are provided")
    print("   • Track your accuracy and statistics")
    print("   • Good luck!\n")
    print("=" * 60)
    input("\nPress Enter to start the game...")

# ============================================================================
# MAIN PROGRAM - Entry point
# ============================================================================
def main():
    """
    Main program function that handles the game loop and replay logic.
    """
    # Show welcome screen
    show_welcome_screen()
    
    # Main game loop - allows replaying
    while True:
        play_hangman()
        
        # Ask if player wants to continue
        if not play_again():
            clear_screen()
            print("\n" + "=" * 60)
            print("Thanks for playing HANGMAN - ENHANCED EDITION!")
            print("Goodbye! 👋")
            print("=" * 60 + "\n")
            break

# ============================================================================
# RUN THE GAME
# ============================================================================
if __name__ == "__main__":
    main()
