"""
Unit tests for the comms module.
"""
import pytest
import sys
import os
import tempfile

# Add the project root to Python path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from comms.COM_LOG import write_on_send, prepare_msg
from comms.EMERGENCY_Morse_HEXCode import MorseHexEncoder, Morse


class TestCOM_LOG:
    """Test COM_LOG functionality."""
    
    def test_prepare_msg(self):
        """Test message preparation."""
        raw_msg = ("123456789.0", "TEST_SYSTEM", "SEND", "Hello World")
        result = prepare_msg(raw_msg)
        expected = "AT: 123456789.0 SYSTEM: TEST_SYSTEM \t SEND, MESSAGE: Hello World \n"
        assert result == expected
    
    def test_write_on_send(self):
        """Test writing messages to log file."""
        raw_msg = ("123456789.0", "TEST_SYSTEM", "SEND", "Test Message")
        
        # Use a temporary file for testing
        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.log') as temp_file:
            temp_filename = temp_file.name
        
        try:
            # Temporarily override the log file
            import comms.COM_LOG as com_log
            original_open = open
            
            def mock_open(file, mode='r', encoding=None):
                if file == 'com.log':
                    return original_open(temp_filename, mode, encoding=encoding)
                return original_open(file, mode, encoding=encoding)
            
            # Monkey patch open function
            import builtins
            builtins.open = mock_open
            
            # Test the function
            result = write_on_send(raw_msg)
            assert result == True
            
            # Check if file was created and contains the message
            with original_open(temp_filename, 'r') as f:
                content = f.read()
                assert "Test Message" in content
                
        finally:
            # Restore original open function
            import builtins
            builtins.open = original_open
            
            # Clean up
            if os.path.exists(temp_filename):
                os.unlink(temp_filename)


class TestMorseHexEncoder:
    """Test MorseHexEncoder functionality."""
    
    def test_morse_code_mapping(self):
        """Test that Morse code mapping contains expected values."""
        assert Morse["A"] == ".-"
        assert Morse["B"] == "-..."
        assert Morse["0"] == "-----"
        assert Morse["1"] == ".----"
        assert Morse["F"] == "..-."
    
    def test_check_msg_valid_hex(self):
        """Test message validation with valid hex characters."""
        encoder = MorseHexEncoder("ABCDEF123456")
        # The constructor calls check_msg internally
        # If it returns True, the message is valid
        assert encoder.check_msg() == True
    
    def test_check_msg_invalid_hex(self):
        """Test message validation with invalid hex characters."""
        encoder = MorseHexEncoder("GHIJKL")  # G-Z are not valid hex
        assert encoder.check_msg() == False
    
    def test_check_msg_mixed_valid_invalid(self):
        """Test message validation with mixed valid and invalid characters."""
        encoder = MorseHexEncoder("ABCG12")  # G is invalid
        assert encoder.check_msg() == False
    
    def test_check_msg_empty(self):
        """Test message validation with empty string."""
        encoder = MorseHexEncoder("")
        assert encoder.check_msg() == True  # Empty string should be valid
    
    def test_encode_valid_message(self):
        """Test encoding a valid hex message."""
        # We need to capture the print output
        import io
        import sys
        
        # Create a string buffer to capture output
        captured_output = io.StringIO()
        sys.stdout = captured_output
        
        try:
            encoder = MorseHexEncoder("A1")
            # The encode method is called in __init__ if check_msg passes
            # It should print the encoded message
            output = captured_output.getvalue()
            assert ".- " in output  # A should be .-
            assert ".---- " in output  # 1 should be .----
        finally:
            sys.stdout = sys.__stdout__
    
    def test_encode_invalid_message(self):
        """Test that invalid messages are not encoded."""
        import io
        import sys
        
        captured_output = io.StringIO()
        sys.stdout = captured_output
        
        try:
            encoder = MorseHexEncoder("GHI")  # Invalid hex
            output = captured_output.getvalue()
            assert "NOT HEXADECIMAL MESSAGE - NOT SEND" in output
        finally:
            sys.stdout = sys.__stdout__


class TestConfig:
    """Test comms configuration."""
    
    def test_comms_config(self):
        """Test that COMMS configuration can be imported."""
        from comms.config import COMMS
        assert isinstance(COMMS, bool)
        assert COMMS == True  # Default value