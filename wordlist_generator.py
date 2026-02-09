import itertools

def generate_wordlist(filename="wordlist.txt"):
    print(f"[*] Generating advanced wordlist: {filename}...")
    
    # Base words (Top common passwords + themes)
    base_words = [
        "password", "123456", "12345678", "1234", "qwerty", "admin", "welcome", "login",
        "google", "secret", "love", "pass", "hunter2", "root", "toor", "kali", "linux",
        "hacker", "test", "user", "guest", "system", "access", "master", "ninja",
        "dragon", "baseball", "football", "shadow", "matrix", "cisco", "oracle",
        "sunshine", "princess", "cookie", "monkey", "letmein", "computer", "orange",
        "freedom", "server", "jordan", "michael", "andrew", "daniel", "joshua",
        "justin", "london", "paris", "super", "flower", "fuck", "shit", "bitch",
        "bastard", "pokemon", "starwars", "naruto", "anime", "marvel", "batman",
        "superman", "joker", "harley", "gaming", "player", "roblox", "minecraft",
        "fortnite", "pubg", "valorant", "league", "legend", "zelda", "mario",
        "sony", "nintendo", "xbox", "playstation", "sega", "steam", "valve",
        "discord", "twitter", "facebook", "instagram", "tiktok", "snapchat", "youtube",
        "amazon", "netflix", "spotify", "apple", "iphone", "samsung", "galaxy",
        "xiaomi", "huawei", "oneplus", "nokia", "motorola", "intel", "amd", "nvidia",
        "ryzen", "geforce", "radeon", "core", "windows", "macos", "android", "ios",
        "james", "john", "robert", "michael", "william", "david", "richard", "joseph",
        "thomas", "charles", "christopher", "daniel", "matthew", "anthony", "donald",
        "mark", "paul", "steven", "andrew", "kenneth", "joshua", "kevin", "brian",
        "george", "edward", "ronald", "timothy", "jason", "jeffrey", "ryan", "jacob",
        "gary", "nicholas", "eric", "jonathan", "stephen", "larry", "justin", "scott",
        "brandon", "benjamin", "samuel", "frank", "gregory", "raymond", "alexander",
        "patrick", "jack", "dennis", "jerry", "tyler", "aaron", "jose", "adam", "nathan",
        "henry", "douglas", "zachary", "peter", "kyle", "walter", "ethan", "jeremy",
        "harold", "keith", "christian", "roger", "noah", "gerald", "terry", "sean",
        "austin", "carl", "arthur", "lawrence", "dylan", "jesse", "jordan", "bryan",
        "billy", "joe", "bruce", "gabriel", "logan", "albert", "willie", "alan",
        "juan", "wayne", "elijah", "randy", "roy", "vincent", "ralph", "eugene",
        "russell", "bobby", "mason", "philip", "louis"
    ]
    
    # Extensions
    years = [str(y) for y in range(1980, 2030)]
    numbers = ["1", "12", "123", "1234", "12345", "0", "01", "69", "007", "11", "22", "33", "666", "777", "888", "999", "2020", "2021", "2022", "2023", "2024", "2025"]
    symbols = ["!", "@", "#", "$", "*", "?", ".", "_", "-"]
    
    # Open file
    with open(filename, "w", encoding="latin-1") as f:
        count = 0
        
        # 1. Write base words (original, upper, title)
        for word in base_words:
            f.write(f"{word}\n")
            f.write(f"{word.upper()}\n")
            f.write(f"{word.capitalize()}\n")
            count += 3
            
        # 2. Base + Numbers (password123)
        for word in base_words:
            for num in numbers:
                f.write(f"{word}{num}\n")
                f.write(f"{word.capitalize()}{num}\n")
                count += 2

        # 3. Base + Year (password2023)
        for word in base_words:
            for year in years:
                f.write(f"{word}{year}\n")
                f.write(f"{word.capitalize()}{year}\n")
                count += 2
                
        # 4. Base + Symbol (password!)
        for word in base_words:
            for sym in symbols:
                f.write(f"{word}{sym}\n")
                f.write(f"{word.capitalize()}{sym}\n")
                count += 2
                
        # 5. Base + Number + Symbol (password123!)
        for word in base_words:
            for num in numbers:
                for sym in symbols:
                    f.write(f"{word}{num}{sym}\n")
                    f.write(f"{word.capitalize()}{num}{sym}\n")
                    count += 2

    print(f"[+] Wordlist generated successfully with {count} passwords.")

if __name__ == "__main__":
    generate_wordlist()
