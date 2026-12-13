speed = ("Average", 200)

print("=" * 40)
print("            TEXT ANALYZER")
print("=" * 40)

text = input("\nEnter your text:\n> ").strip()

if not text:
    print("\nYou didn't enter any text.")
else:
    find = input("\nWord to search (optional): ").strip()

    words = text.split()
    word_count = len(words)
    total_chars = len(text)
    no_space_chars = len(text.replace(" ", ""))

    avg_len = no_space_chars / word_count
    read_time = (word_count / speed[1]) * 60

    longest = max(words, key=len)
    shortest = min(words, key=len)
    first_3 = " ".join(words[:3])
    last_3 = " ".join(words[-3:])

    matches = text.lower().count(find.lower()) if find else 0

    if word_count < 50:
        size = "Short"
    elif word_count <= 200:
        size = "Medium"
    else:
        size = "Long"

    print("\n" + "=" * 40)
    print("               REPORT")
    print("=" * 40)
    print(f"Words           : {word_count}")
    print(f"Characters      : {total_chars}")
    print(f"Without spaces  : {no_space_chars}")
    print(f"Avg word length : {avg_len:.2f}")
    print(f"Reading time    : {read_time:.1f} sec ({speed[0]})")
    print("-" * 40)
    print(f"Longest word    : {longest} ({len(longest)})")
    print(f"Shortest word   : {shortest} ({len(shortest)})")
    print(f"First 3 words   : {first_3}")
    print(f"Last 3 words    : {last_3}")
    if find:
        print(f"Found '{find}'    : {matches} times")
    print("-" * 40)
    print(f"Text size       : {size}")
    print("=" * 40)