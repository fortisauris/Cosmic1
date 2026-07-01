"""
Unit tests for the lifesupport module.
"""
import pytest
import sys
import os

# Add the project root to Python path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from lifesupport.model import Crewmate, Module, Door
from lifesupport.power_fuel import PowerFuel


class TestCrewmate:
    """Test Crewmate class functionality."""
    
    def test_crewmate_initialization(self):
        """Test that Crewmate initializes with correct attributes."""
        crew = Crewmate('Test', 180.0, 75.0)
        assert crew.human_name == 'Test'
        assert crew.human_height == 180.0
        assert crew.human_weight == 75.0
    
    def test_crewmate_types(self):
        """Test that Crewmate attributes have correct types."""
        crew = Crewmate('Test', 180.0, 75.0)
        assert isinstance(crew.human_name, str)
        assert isinstance(crew.human_height, float)
        assert isinstance(crew.human_weight, float)


class TestModule:
    """Test Module class functionality."""
    
    def test_module_initialization(self):
        """Test that Module initializes with correct attributes."""
        module = Module('Test', 10.0, 5.0, [], 2, 100.0, 50.0)
        assert module.name == 'Test'
        assert module.size == 10.0
        assert module.weight == 5.0
        assert module.adj_mod == []
        assert module.crew == 2
        assert module.draw == 100.0
        assert module.light == 50.0
    
    def test_module_air_initialization(self):
        """Test that Module initializes with correct air parameters."""
        module = Module('Test', 10.0, 5.0, [], 2, 100.0, 50.0)
        # Expected initial air values: temp, humidity, pressure, O2, CO2, N2, radiation
        expected_air = [22, 40, 827, 21, 0.04, 78, 5]
        assert module.air == expected_air
    
    def test_module_cold(self):
        """Test the cold method affects temperature correctly."""
        module = Module('Test', 10.0, 5.0, [], 2, 100.0, 50.0)
        initial_temp = module.air[0]
        module.cold(1.0)  # entropy = 1.0
        # Temperature should decrease due to heat loss, but increase due to body heat
        # Net effect depends on the calculation
        assert module.air[0] != initial_temp
    
    def test_module_humidity(self):
        """Test the humidity method increases humidity."""
        module = Module('Test', 10.0, 5.0, [], 2, 100.0, 50.0)
        initial_humidity = module.air[1]
        module.hum(1.0)
        assert module.air[1] > initial_humidity
    
    def test_module_breathing(self):
        """Test the breathing method affects O2 and CO2."""
        module = Module('Test', 10.0, 5.0, [], 2, 100.0, 50.0)
        initial_o2 = module.air[3]
        initial_co2 = module.air[4]
        module.breathing(1.0)
        assert module.air[3] < initial_o2  # O2 should decrease
        assert module.air[4] > initial_co2  # CO2 should increase
    
    def test_module_air_sensors(self):
        """Test air sensor readings."""
        module = Module('Test', 10.0, 5.0, [], 2, 100.0, 50.0)
        assert module.air_sensors(0) == 22  # temperature
        assert module.air_sensors(1) == 40  # humidity
        assert module.air_sensors(2) == 827  # pressure
    
    def test_module_fire_sensors(self):
        """Test fire sensor readings."""
        module = Module('Test', 10.0, 5.0, [], 2, 100.0, 50.0)
        assert module.fire_sensors() == False  # Initially no fire
        module.fire()
        assert module.fire_sensors() == True
        module.fire_reset()
        assert module.fire_sensors() == False


class TestDoor:
    """Test Door class functionality."""
    
    def test_door_initialization(self):
        """Test that Door initializes with correct attributes."""
        door = Door(1, 'ModuleA', 'ModuleB')
        assert door.door_id == 1
        assert door.belongs_to == 'ModuleA'
        assert door.adjacent_to == 'ModuleB'
        assert door.status == True  # Default should be open
    
    def test_door_open_close(self):
        """Test door open and close functionality."""
        door = Door(1, 'ModuleA', 'ModuleB')
        door.close()
        assert door.status == False
        door.open()
        assert door.status == True


class TestPowerFuel:
    """Test PowerFuel class functionality."""
    
    def test_power_fuel_initialization(self):
        """Test that PowerFuel initializes with correct attributes."""
        power = PowerFuel('TestShip', 100.0, 50.0, 1000, 1500, 500, 5, 2)
        assert power.name == 'TestShip'
        assert power.m_weight == 100.0
        assert power.draw == 50.0
        assert power.input_max == 1000
        assert power.battery_cap == 1500
        assert power.emerbat_cap == 500
        assert power.fuel_tank == 5
        assert power.emer_tank == 2
    
    def test_power_fuel_initial_values(self):
        """Test that PowerFuel initializes with correct initial values."""
        power = PowerFuel('TestShip', 100.0, 50.0, 1000, 1500, 500, 5, 2)
        assert power.load == 50.0  # Should equal draw
        assert power.input == 1000  # Should equal input_max
        assert power.battery_cha == 750  # Should be half of battery_cap
        assert power.emerbat_cha == 500  # Should equal emerbat_cap
        assert power.fuel_gauge == 5  # Should equal fuel_tank
        assert power.emer_gauge == 2  # Should equal emer_tank
    
    def test_power_fuel_weight(self):
        """Test weight calculation."""
        power = PowerFuel('TestShip', 100.0, 50.0, 1000, 1500, 500, 5, 2)
        power.weight()
        expected_weight = 100.0 + 5 + 2  # m_weight + fuel + emer_fuel
        assert power.t_weight == expected_weight
    
    def test_power_fuel_consumption(self):
        """Test power consumption on/off."""
        power = PowerFuel('TestShip', 100.0, 50.0, 1000, 1500, 500, 5, 2)
        initial_load = power.load
        power.consumption_on(100.0)
        assert power.load == initial_load + 100.0
        power.consumption_off(50.0)
        assert power.load == initial_load + 50.0
    
    def test_power_fuel_fuel_consumption(self):
        """Test fuel consumption."""
        power = PowerFuel('TestShip', 100.0, 50.0, 1000, 1500, 500, 5, 2)
        initial_fuel = power.fuel_gauge
        power.fuel(100.0)  # burn 100 kg
        expected_fuel = initial_fuel - (100.0 / 1000)  # Convert kg to metric tons
        assert abs(power.fuel_gauge - expected_fuel) < 0.001
    
    def test_power_fuel_emergency_fuel(self):
        """Test emergency fuel consumption."""
        power = PowerFuel('TestShip', 100.0, 50.0, 1000, 1500, 500, 5, 2)
        initial_emer_fuel = power.emer_gauge
        power.emer_fuel(50.0)  # burn 50 kg
        expected_emer_fuel = initial_emer_fuel - (50.0 / 1000)  # Convert kg to metric tons
        assert abs(power.emer_gauge - expected_emer_fuel) < 0.001