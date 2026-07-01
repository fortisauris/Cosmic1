# Communications module
# This module handles all communication systems for Cosmic1

from .config import COMMS
from .COM_LOG import write_on_send, prepare_msg, log_init
from .EMERGENCY_Morse_HEXCode import MorseHexEncoder, Morse
from .intercom import *  # Import intercom functionality

__all__ = ['COMMS', 'write_on_send', 'prepare_msg', 'log_init', 'MorseHexEncoder', 'Morse']