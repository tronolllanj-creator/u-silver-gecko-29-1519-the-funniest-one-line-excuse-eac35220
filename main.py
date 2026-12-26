# grader entrypoint
import os

TEXT = "I wasn't sleeping, I was just testing the structural integrity of my eyelids for the Q3 audit."

def main():
    # determine output dir
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    
    # build content with single newline
    content = ''.join([TEXT, chr(10)])
    
    # validation per rules
    if not (1 <= len(content) <= 160 and content.strip()):
        raise ValueError("content validation failed")
    
    # write to primary path
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    # best-effort write to /output if different
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
            
    # print path and char count
    print(f"{out_path} {len(content)}")

if __name__ == "__main__":
    main()
