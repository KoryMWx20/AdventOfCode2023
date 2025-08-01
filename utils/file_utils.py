def read_file_as_string(filepath):
    """Reads the entire contents of a file and returns it as a string."""
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()

def read_file_as_lines(filepath):
    """Reads a file and returns a list of its lines (stripped of newlines)."""
    with open(filepath, "r", encoding="utf-8") as f:
        return [line.rstrip('\n') for line in f]

def read_file_as_ints(filepath):
    """Reads a file and returns a list of integers, one per line."""
    with open(filepath, "r", encoding="utf-8") as f:
        return [int(line.strip()) for line in f if line.strip()]