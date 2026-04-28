import json


class JsonParser:
    """
    JSON Parser for parsing and storing JSON records
    Converts JSON strings to Python dictionaries and maintains a collection
    """
    
    def __init__(self):
        # Initialize empty collection for parsed records
        self.parsed_records = []
    
    
    def add(self, json_string):
        # Parse JSON string to dictionary
        parsed_item = self._parse_json_string(json_string)
        
        # Add to collection
        self._add_to_collection(parsed_item)
    
    
    def get_all(self):
        # Return all parsed records
        return self._retrieve_all_records()
    
    
    def _parse_json_string(self, json_string):
        # Convert JSON string to Python dictionary
        try:
            dictionary_object = json.loads(json_string)
            return dictionary_object
        except json.JSONDecodeError as parse_error:
            # Re-raise exception to be handled by caller
            raise parse_error
    
    
    def _add_to_collection(self, record):
        # Append record to internal collection
        self.parsed_records.append(record)
    
    
    def _retrieve_all_records(self):
        # Return copy of all records
        return self.parsed_records
    
    
    def get_count(self):
        # Return number of parsed records
        return len(self.parsed_records)
    
    
    def clear(self):
        # Clear all parsed records
        self.parsed_records = []
    
    
    def get_record(self, index):
        # Get specific record by index
        if 0 <= index < len(self.parsed_records):
            return self.parsed_records[index]
        return None
