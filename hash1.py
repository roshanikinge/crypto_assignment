import hashlib

def print_hash(hash_bytes):
    print(hash_bytes.hexdigest())

def main():
    input_text = input("Enter text: ").strip()

    if not input_text:
        print("No input provided.")
        return

    # MD5 hash
    md5_hash = hashlib.md5(input_text.encode())
    print("MD5: ", end="")
    print_hash(md5_hash)

    # SHA1 hash
    sha1_hash = hashlib.sha1(input_text.encode())
    print("SHA1: ", end="")
    print_hash(sha1_hash)

if __name__ == "__main__":
    main()