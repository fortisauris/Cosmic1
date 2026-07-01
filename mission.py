"""
Main mission control module for Cosmic1.

This module provides mission status management and system checks.
"""
from comms.config import COMMS
from enum import Enum
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class MissionStatus(Enum):
    """Mission status enumeration."""
    PREPARATION = "PREPARATION"
    ACTIVE = "ACTIVE"
    EMERGENCY = "EMERGENCY"
    COMPLETED = "COMPLETED"
    ABORTED = "ABORTED"


# Current mission status
MISSION_STATUS = MissionStatus.PREPARATION


def check_communications() -> bool:
    """
    Check communication systems and warn if in emergency mode.
    
    Returns:
        bool: True if communications are normal, False if in emergency fallback
    """
    if MISSION_STATUS == MissionStatus.EMERGENCY and not COMMS:
        logger.warning("COMMS ARE FALLBACK TO EMERGENCY Morse_HEX Simplex Radio !!!")
        return False
    return True


def check_mission_status() -> dict:
    """
    Get current mission status and system health.
    
    Returns:
        dict: Dictionary containing mission status and system information
    """
    return {
        'mission_status': MISSION_STATUS.value,
        'comms_active': COMMS,
        'comms_healthy': check_communications(),
        'timestamp': __import__('datetime').datetime.now().isoformat()
    }


def set_mission_status(new_status: MissionStatus) -> None:
    """
    Set the mission status.
    
    Args:
        new_status (MissionStatus): The new mission status
    """
    global MISSION_STATUS
    logger.info(f"Mission status changing from {MISSION_STATUS.value} to {new_status.value}")
    MISSION_STATUS = new_status


if __name__ == '__main__':
    # Perform system checks
    logger.info("Starting Cosmic1 mission control...")
    
    # Check communications
    comms_ok = check_communications()
    logger.info(f"Communications check: {'PASS' if comms_ok else 'FAIL'}")
    
    # Display mission status
    status_info = check_mission_status()
    logger.info(f"Current mission status: {status_info['mission_status']}")
    logger.info(f"Communications active: {status_info['comms_active']}")
    
    # Example of setting mission status
    # set_mission_status(MissionStatus.ACTIVE)