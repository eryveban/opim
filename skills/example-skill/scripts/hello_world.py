#!/usr/bin/env python3
"""
Example script for the example-skill.
This demonstrates how to include executable code in a skill.
"""

def hello_world(name="World"):
    """Return a greeting message."""
    return f"Hello, {name}!"

def main():
    """Main function when run as script."""
    import sys
    name = sys.argv[1] if len(sys.argv) > 1 else "World"
    print(hello_world(name))

if __name__ == "__main__":
    main()