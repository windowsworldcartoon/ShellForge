#!/usr/bin/env python3
"""
ShellForge CLI Tool
"""

import subprocess
import shlex
import argparse
import logging
import os
import json

def run_shell_command(command):
    logging.info(f"Running shell command: {command}")
    try:
        result = subprocess.run(shlex.split(command), capture_output=True, text=True)
        print(result.stdout)
        if result.stderr:
            print(result.stderr)
    except Exception as e:
        print(f"Error running command: {e}")

def simulate_error(exception_name, message):
    logging.info(f"Simulating error: {exception_name} - {message}")
    try:
        raise Exception(message)
    except Exception as e:
        print(f"{exception_name}: {e}")

def main():
    log_file = 'C:/Users/ladyt/.shell/logging'
    os.makedirs(os.path.dirname(log_file), exist_ok=True)
    logging.basicConfig(filename=log_file, level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

    parser = argparse.ArgumentParser(description="ShellForge CLI Tool")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Help command
    subparsers.add_parser("help", help="Show help message")

    # Run command
    run_parser = subparsers.add_parser("run", help="Run a shell command")
    run_parser.add_argument("cmd", nargs="+", help="The shell command to run")

    # Error command
    error_parser = subparsers.add_parser("error", help="Simulate an error")
    error_parser.add_argument("exception", help="Exception name")
    error_parser.add_argument("message", help="Error message")
    init = subparsers.add_parser("init", help="Initialize ShellForge")
    init.add_argument("-y", "--yes", action="store_true", help="Confirm initialization without prompting")

    args, unknown = parser.parse_known_args()

    if unknown:
        logging.info("Unknown command encountered")
        print("error UnknownCommand \"Unknown command\"")
        return

    if args.command == "help" or not args.command:
        logging.info("Displaying help message")
        print("Welcome to ShellForge!")
        print("Available commands:")
        print("  help          - Show this help message")
        print("  run <command> - Run a shell command")
        print("  error <exception> <message> - Simulate an error")

        return

    if args.command == "run":
        run_shell_command(" ".join(args.cmd))
    elif args.command == "error":
        simulate_error(args.exception, args.message)
    elif args.command == "init":
        json1 = {
            "name": os.path.basename(os.getcwd()),
            "version": "1.0.0",
            "description": "ShellForge CLI Tool",
            "file": "shellforge.py",
            "git": "https://github.com/yourusername/shellforge",
        }
        if args.yes:
            with open("shellforge.json", "w") as f:
                json.dump(json1, f, indent=4)
            print("ShellForge initialized successfully")
        else:
            name = input("Enter the name of the shellforge tool: ")
            version = input("Enter the version of the shellforge tool: ")
            description = input("Enter the description of the shellforge tool: ")
            file = input("Enter the file name of the shellforge tool: ")
            git = input("Enter the git repository of the shellforge tool: ")
            json1["name"] = name
            json1["version"] = version
            json1["description"] = description
            json1["file"] = file
            json1["git"] = git
            with open("shellforge.json", "w") as f:
                json.dump(json1, f, indent=4)
            print("ShellForge initialized successfully")

if __name__ == "__main__":
    main()
