# parser/cli.py
import sys
import json
from parser.extractor import extract_text
from parser.nlp_parser import parse_resume

def main():
    if len(sys.argv) < 2:
        print("Usage: python -m parser.cli <resume_file>")
        return

    file_path = sys.argv[1]
    text = extract_text(file_path)
    result = parse_resume(text)
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
