# cgi.py - Temporary monkey patch for Python 3.13 compatibility
def parse_header(line):
    return line, {}
