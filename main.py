#!/usr/bin/env python3
"""
Cold Brew Concentrate Recipe Generator
Writes entry to MAKEFUN_OUTPUT_DIR/entry.txt or /output/entry.txt
"""
import os
import sys

ENTRY_TEXT = "1: 100g coffee 540g water breadcrumb-coarse grind like sand. 2: steep jar 18h fridge. 3: rinse paper filter hot water. 4: strain rest 10min. 5: dilute 1:2 serve ice."

def main():
    # Determine output directory
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    
    # Create directory if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)
    
    # Write entry file
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    
    # Print verification info
    char_count = len(ENTRY_TEXT)
    byte_count = len(ENTRY_TEXT.encode("utf-8"))
    print(f"Entry written to: {entry_path}")
    print(f"Character count: {char_count}")
    print(f"Byte count: {byte_count}")
    print(f"Entry text: {ENTRY_TEXT}")

if __name__ == "__main__":
    main()