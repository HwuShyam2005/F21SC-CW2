#!/usr/bin/env python3
from task_manager import TaskManager
import argparse
from gui import GUI


def main():
    # Initialize command line argument parser
    arg_parser = argparse.ArgumentParser()
    
    # Define command line arguments
    arg_parser.add_argument("-u", dest="visitor_uuid", type=str, default="")
    arg_parser.add_argument("-d", dest="document_uuid", type=str, default="")
    arg_parser.add_argument("-t", dest="task_identifier", type=str)
    arg_parser.add_argument("-g", dest="gui_mode", type=str, default="yes")
    arg_parser.add_argument("-f", dest="json_file", type=str, default="issuu_cw2.json")
    
    # Parse arguments into dictionary
    parsed_args = vars(arg_parser.parse_args())
    
    # Extract visitor UUID
    visitor_uuid = parsed_args["visitor_uuid"]
    
    # Extract document UUID
    document_uuid = parsed_args["document_uuid"]
    
    # Extract task identifier
    task_identifier = parsed_args["task_identifier"]
    
    # Extract display mode preference
    display_mode = parsed_args.get("gui_mode", "yes")
    
    # Extract JSON file path
    json_file = parsed_args["json_file"]
    
    # Load and parse JSON data from file
    parsed_data = TaskManager.load_file(json_file)
    
    # Check if GUI display mode is enabled
    if display_mode == "yes":
        # Create GUI application instance
        gui_app = GUI(parsed_data)
        
        # Launch GUI application
        gui_app.run()
    else:
        # Execute task in command line interface mode
        TaskManager.task_handler(document_uuid, visitor_uuid, task_identifier, parsed_data, None, True)


# Script entry point
if __name__ == "__main__":
    main()
