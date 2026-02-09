import threading
from queue import Queue
from colorama import Fore
from hash_util import HashUtil
import time
import itertools
import string

class HashCracker:
    def __init__(self, target_hash, algorithm=None):
        self.target_hash = target_hash
        self.algorithm = algorithm
        self.found_password = None
        self.stop_event = threading.Event()
        
        # Auto-detect algorithm if not provided
        if not self.algorithm:
            self.algorithm = HashUtil.identify_hash(target_hash)
            if self.algorithm == "Unknown":
                print(Fore.RED + "[!] Could not identify hash type. Please specify manually.")
                self.algorithm = "MD5" # Default fallback
            else:
                print(Fore.CYAN + f"[*] Auto-detected Hash Type: {self.algorithm}")

    def dictionary_attack(self, wordlist_path):
        """Performs a dictionary attack using a wordlist."""
        print(Fore.YELLOW + f"[*] Starting Dictionary Attack using {wordlist_path}...")
        
        try:
            with open(wordlist_path, 'r', encoding='latin-1') as f:
                for line in f:
                    if self.stop_event.is_set():
                        break
                        
                    word = line.strip()
                    hashed_word = HashUtil.hash_text(word, self.algorithm)
                    
                    if hashed_word == self.target_hash:
                        self.found_password = word
                        self.stop_event.set()
                        return word
                        
        except FileNotFoundError:
            print(Fore.RED + f"[!] Wordlist file not found: {wordlist_path}")
            
        return None

    def brute_force_attack(self, max_length=4, charset=string.digits):
        """Performs a brute-force attack (recommended for short passwords only)."""
        print(Fore.YELLOW + f"[*] Starting Brute Force Attack (Max Length: {max_length})...")
        
        for length in range(1, max_length + 1):
            if self.stop_event.is_set():
                break
                
            print(Fore.CYAN + f"[*] Checking length {length}...")
            
            # Generate all combinations
            for guess in itertools.product(charset, repeat=length):
                if self.stop_event.is_set():
                    break
                    
                word = "".join(guess)
                hashed_word = HashUtil.hash_text(word, self.algorithm)
                
                if hashed_word == self.target_hash:
                    self.found_password = word
                    self.stop_event.set()
                    return word
                    
        return None

    def threaded_dictionary_attack(self, wordlist_path, threads=10):
        """Multi-threaded dictionary attack."""
        print(Fore.YELLOW + f"[*] Starting Multi-threaded Dictionary Attack ({threads} threads)...")
        
        queue = Queue()
        
        # Load words into queue
        try:
            with open(wordlist_path, 'r', encoding='latin-1') as f:
                for line in f:
                    queue.put(line.strip())
        except FileNotFoundError:
             print(Fore.RED + f"[!] Wordlist file not found: {wordlist_path}")
             return

        def worker():
            while not queue.empty() and not self.stop_event.is_set():
                word = queue.get()
                hashed_word = HashUtil.hash_text(word, self.algorithm)
                
                if hashed_word == self.target_hash:
                    self.found_password = word
                    self.stop_event.set()
                
                queue.task_done()

        thread_list = []
        for _ in range(threads):
            t = threading.Thread(target=worker)
            thread_list.append(t)
            t.start()
            
        for t in thread_list:
            t.join()
            
        return self.found_password
