import gzip


class Reader:
    """
    File Reader with automatic compression detection
    Reads text files line by line with support for gzip-compressed files
    Automatically detects file format and uses appropriate reader
    """
    
    # Constants for file type detection
    GZIP_MAGIC_NUMBER = b'\x1f\x8b'
    DEFAULT_ENCODING = "utf-8"
    
    
    def __init__(self, file_path):
        # Store file path
        self.file_path = file_path
        
        # Detect file type and open appropriate reader
        self.file_handle = self._open_file_with_detection()
    
    
    def _open_file_with_detection(self):
        # Detect if file is compressed
        is_compressed = self._detect_compression()
        
        # Open file with appropriate method
        if is_compressed:
            return self._open_compressed_file()
        else:
            return self._open_regular_file()
    
    
    def _detect_compression(self):
        # Read first two bytes to check for gzip magic number
        file_signature = self._read_file_signature()
        
        # Compare with gzip magic number
        return file_signature == self.GZIP_MAGIC_NUMBER
    
    
    def _read_file_signature(self):
        # Open file in binary mode to read signature
        with open(self.file_path, "rb") as binary_file:
            # Read first two bytes
            signature_bytes = binary_file.read(2)
        
        return signature_bytes
    
    
    def _open_compressed_file(self):
        # Open gzip-compressed file in text mode
        compressed_reader = gzip.open(
            self.file_path,
            "rt",
            encoding=self.DEFAULT_ENCODING
        )
        return compressed_reader
    
    
    def _open_regular_file(self):
        # Open regular text file
        text_reader = open(
            self.file_path,
            "r",
            encoding=self.DEFAULT_ENCODING
        )
        return text_reader
    
    
    def read_line(self):
        # Read and return next line from file
        return self._get_next_line()
    
    
    def _get_next_line(self):
        # Read single line from file handle
        line_content = self.file_handle.readline()
        return line_content
    
    
    def read_all_lines(self):
        # Read all remaining lines
        all_lines = self.file_handle.readlines()
        return all_lines
    
    
    def close(self):
        # Close file handle
        self._close_file_handle()
    
    
    def _close_file_handle(self):
        # Close the file if it's open
        if self.file_handle:
            self.file_handle.close()
    
    
    def __enter__(self):
        # Support context manager protocol
        return self
    
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        # Close file when exiting context
        self.close()
