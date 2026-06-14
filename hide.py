import sys
import subprocess

# Check if you forgot to provide the JavaScript code
if len(sys.argv) < 2:
    print("Error: Please provide JavaScript code in quotes.", file=sys.stderr)
    sys.exit(1)

# Get code from the command line argument
js_code = sys.argv[1]

# Execute using Node.js
result = subprocess.run(
    ["node", "-e", js_code],
    capture_output=True,
    text=True
)

# Print output
print(result.stdout, end="")

# If execution failed, print the error and exit
if result.returncode != 0:
    print(result.stderr, end="", file=sys.stderr)
    sys.exit(result.returncode)