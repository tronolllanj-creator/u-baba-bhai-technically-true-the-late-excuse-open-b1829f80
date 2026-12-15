# Standard library imports
import os
import sys

# Verbatim required output string constant
LINE = "Someone statistically had to be the last person to arrive, and I merely respected the mathematics."

def main():
    # Determine output directory from environment or default
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    
    # Prepare content with a single trailing newline
    content = LINE + "\n"
    
    # Validate content according to rules
    raw_line = LINE
    if not (1 <= len(content) <= 180 and content.strip() and content.count(chr(10)) == 1):
        raise ValueError("Invalid content length or empty string")
        
    # Ensure exactly one line
    if "\n" in raw_line or "\r" in raw_line:
        raise ValueError("Content must be exactly one line")
        
    # Write to primary output location
    os.makedirs(out_dir, exist_ok=True)
    primary_path = os.path.join(out_dir, "entry.txt")
    with open(primary_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    # Best-effort write to /output if different
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
            
    # Print output path and character count of the line
    print(f"{primary_path} {len(raw_line)}")

if __name__ == "__main__":
    main()
