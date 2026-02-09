import argparse
import sys
import time
from colorama import init, Fore
from cracker_core import HashCracker

init(autoreset=True)

def banner():
    print(Fore.MAGENTA + r"""
    __  __           __       ____             __           
   / / / /___ ______/ /_     / __ )__  _______/ /____  _____
  / /_/ / __ `/ ___/ __ \   / __  / / / / ___/ __/ _ \/ ___/
 / __  / /_/ (__  ) / / /  / /_/ / /_/ (__  ) /_/  __/ /    
/_/ /_/\__,_/____/_/ /_/  /_____/\__,_/____/\__/\___/_/     
    """ + Fore.WHITE + "    >> Hash-Buster: Advanced Hash Cracker <<\n")

def main():
    banner()
    parser = argparse.ArgumentParser(description="Hash-Buster - Multi-threaded Hash Cracker")
    parser.add_argument("hash", nargs="?", help="The hash string to crack")
    parser.add_argument("--wordlist", "-w", help="Path to wordlist file (default: wordlist.txt)")
    parser.add_argument("--algorithm", "-a", help="Hash algorithm (md5, sha1, sha256). Auto-detected if omitted.")
    parser.add_argument("--brute", "-b", action="store_true", help="Enable Brute Force mode (Digits only, max length 6)")
    parser.add_argument("--threads", "-t", type=int, default=10, help="Number of threads (default: 10)")
    parser.add_argument("--generate-wordlist", "-g", action="store_true", help="Generate a large wordlist (wordlist.txt)")
    
    args = parser.parse_args()

    # Mode 0: Generate Wordlist
    if args.generate_wordlist:
        try:
            import wordlist_generator
            wordlist_generator.generate_wordlist()
        except ImportError:
            print(Fore.RED + "[!] wordlist_generator.py not found.")
        sys.exit(0)

    if not args.hash:
        parser.print_help()
        sys.exit(1)
    
    cracker = HashCracker(args.hash, args.algorithm)
    
    start_time = time.time()
    result = None
    
    if args.brute:
        # Brute force mode (limited demo)
        print(Fore.RED + "[!] Warning: Brute force is slow. Limiting to 6 digits for demo.")
        result = cracker.brute_force_attack(max_length=6)
    else:
        # Dictionary attack (Default)
        wlist = args.wordlist if args.wordlist else "wordlist.txt"
        result = cracker.threaded_dictionary_attack(wlist, threads=args.threads)
        
    end_time = time.time()
    duration = end_time - start_time
    
    print(Fore.WHITE + "-" * 50)
    if result:
        print(Fore.GREEN + f"[+] PASSWORD FOUND: {result}")
        print(Fore.CYAN + f"[*] Time taken: {duration:.2f} seconds")
    else:
        print(Fore.RED + "[-] Password not found in wordlist/search space.")
        print(Fore.CYAN + f"[*] Time taken: {duration:.2f} seconds")

if __name__ == "__main__":
    main()
