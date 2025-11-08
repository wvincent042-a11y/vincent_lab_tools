# -*- coding: utf-8 -*-
"""
Created on Fri Nov  7 17:12:43 2025

@author: Vincent
"""

import math
import sys

gas_const = 8.3144621

class GasVolumeCalculator:
    """
    A comprehensive gas volume calculator with error handling and testing capabilities
    """
    
    def __init__(self):
        self.test_results = []
    
    def compute_gas_volume(self, pressure, temperature, moles):
        """
        Calculate gas volume using ideal gas law: PV = nRT
        
        Args:
            pressure (float): Pressure in Pascals (must be > 0)
            temperature (float): Temperature in Kelvin (must be >= 0)
            moles (float): Number of moles (must be >= 0)
        
        Returns:
            float: Volume in cubic meters
        
        Raises:
            ValueError: For physically impossible input values
            OverflowError: For calculations that exceed float limits
        """
        try:
            # Input validation with detailed error messages
            if not isinstance(pressure, (int, float)) or not isinstance(temperature, (int, float)) or not isinstance(moles, (int, float)):
                raise ValueError("All inputs must be numeric values")
            
            if math.isnan(pressure) or math.isnan(temperature) or math.isnan(moles):
                raise ValueError("Input values cannot be NaN")
            
            if math.isinf(pressure) or math.isinf(temperature) or math.isinf(moles):
                raise ValueError("Input values cannot be infinite")
            
            if pressure <= 0:
                raise ValueError("Pressure must be positive and non-zero")
            
            if temperature < 0:
                raise ValueError("Temperature cannot be negative in Kelvin (absolute zero is 0K)")
            
            if moles < 0:
                raise ValueError("Number of moles cannot be negative")
            
            # Check for potential overflow before calculation
            if (moles * gas_const * temperature) > sys.float_info.max:
                raise OverflowError("Calculation would exceed maximum float value")
            
            if pressure < sys.float_info.min * 1000:
                raise OverflowError("Pressure value is too small for accurate calculation")
            
            # Calculate volume using ideal gas law: V = nRT/P
            volume = (moles * gas_const * temperature) / pressure
            
            # Check for underflow
            if abs(volume) < sys.float_info.min * 1000 and volume != 0:
                raise OverflowError("Result is too small for accurate representation")
                
            return volume
            
        except OverflowError:
            raise
        except ZeroDivisionError:
            raise ValueError("Pressure cannot be zero")
        except Exception as e:
            raise ValueError(f"Calculation error: {str(e)}")
    
    def get_validated_input(self, prompt, input_type=float, allow_zero=False, min_value=None, max_value=None):
        """
        Safely get validated input from user with comprehensive error handling
        
        Args:
            prompt (str): Message to display to user
            input_type: Type of input expected (float, int)
            allow_zero (bool): Whether zero is acceptable
            min_value: Minimum allowed value
            max_value: Maximum allowed value
        
        Returns:
            Validated input value
        """
        while True:
            try:
                user_input = input(prompt).strip()
                
                # Handle empty input
                if not user_input:
                    print("Error: Input cannot be empty. Please try again.")
                    continue
                
                # Convert input
                value = input_type(user_input)
                
                # Check for special float values
                if math.isnan(value) or math.isinf(value):
                    print("Error: Please enter a finite, real number.")
                    continue
                
                # Validate bounds
                if not allow_zero and value == 0:
                    print("Error: Value must be non-zero. Please try again.")
                    continue
                
                if value < 0:
                    print("Error: Value cannot be negative. Please try again.")
                    continue
                
                if min_value is not None and value < min_value:
                    print(f"Error: Value must be at least {min_value}. Please try again.")
                    continue
                
                if max_value is not None and value > max_value:
                    print(f"Error: Value must be at most {max_value}. Please try again.")
                    continue
                
                return value
                
            except ValueError:
                print(f"Error: Please enter a valid {input_type.__name__}.")
            except KeyboardInterrupt:
                print("\n\nInput cancelled by user.")
                raise
            except Exception as e:
                print(f"Unexpected error: {e}. Please try again.")
    
    def get_temperature_input(self):
        """Safely get temperature input with Kelvin validation"""
        prompt = "Enter temperature in Kelvin (≥ 0): "
        return self.get_validated_input(prompt, allow_zero=True, min_value=0)
    
    def get_pressure_input(self):
        """Safely get pressure input with positive validation"""
        prompt = "Enter pressure in Pascals (> 0): "
        return self.get_validated_input(prompt, allow_zero=False, min_value=sys.float_info.min)
    
    def get_moles_input(self):
        """Safely get moles input with non-negative validation"""
        prompt = "Enter number of moles (≥ 0): "
        return self.get_validated_input(prompt, allow_zero=True, min_value=0)
    
    def display_welcome(self):
        """Display welcome message and program information"""
        print("=" * 70)
        print("                  GAS VOLUME CALCULATOR")
        print("=" * 70)
        print("This program calculates gas volume using the Ideal Gas Law:")
        print("                     PV = nRT")
        print()
        print("Where:")
        print("  P = Pressure in Pascals (Pa)")
        print("  V = Volume in cubic meters (m³)")
        print("  n = Number of moles (mol)")
        print(f"  R = Gas constant ({gas_const} J/(mol·K))")
        print("  T = Temperature in Kelvin (K)")
        print()
        print("Features:")
        print("  • Comprehensive error handling")
        print("  • Input validation")
        print("  • Multiple unit conversions")
        print("  • Physical constraint checking")
        print("=" * 70)
    
    def display_results(self, pressure, moles, temperature, volume):
        """Display calculation results in a formatted way"""
        # Convert to other units
        liters = volume * 1000
        milliliters = volume * 1e6
        cubic_feet = volume * 35.3147
        
        print("\n" + "=" * 70)
        print("                      CALCULATION RESULTS")
        print("=" * 70)
        print(f"Pressure (P):      {pressure:>15,.2f} Pa")
        print(f"Moles (n):         {moles:>15.6f} mol")
        print(f"Temperature (T):   {temperature:>15.2f} K")
        print(f"Gas constant (R):  {gas_const:>15} J/(mol·K)")
        print("-" * 70)
        print(f"Gas volume (V):    {volume:>15.9f} m³")
        print(f"                   {liters:>15.6f} liters")
        print(f"                   {milliliters:>15.2f} mL")
        print(f"                   {cubic_feet:>15.6f} ft³")
        print("=" * 70)
        
        # Additional information
        notes = []
        if moles == 0:
            notes.append("• Volume is zero because number of moles is zero")
        if temperature == 0:
            notes.append("• At absolute zero (0K), gases would theoretically have zero volume")
        if volume < 1e-9:
            notes.append("• Volume is extremely small (sub-nanometer scale)")
        if volume > 1e6:
            notes.append("• Volume is very large (industrial scale)")
        
        if notes:
            print("\nNotes:")
            for note in notes:
                print(f"  {note}")
    
    def run_test_suite(self):
        """Run comprehensive test suite"""
        print("\n" + "=" * 70)
        print("                      RUNNING TEST SUITE")
        print("=" * 70)
        
        test_cases = [
            # (name, pressure, moles, temperature, should_succeed, expected_error)
            ("Normal case", 100.0, 1.0, 273.0, True, None),
            ("Zero pressure", 0.0, 1.0, 273.0, False, "Pressure must be positive"),
            ("Negative pressure", -100.0, 1.0, 273.0, False, "Pressure must be positive"),
            ("Negative moles", 100.0, -1.0, 273.0, False, "Number of moles cannot be negative"),
            ("Negative temperature", 100.0, 1.0, -273.0, False, "Temperature cannot be negative"),
            ("Zero moles", 100.0, 0.0, 273.0, True, None),
            ("Absolute zero", 100.0, 1.0, 0.0, True, None),
            ("Very small values", 1e-10, 1e-10, 1e-10, True, None),
            ("Large values", 1e5, 1000.0, 1000.0, True, None),
        ]
        
        for name, p, n, t, should_succeed, expected_error in test_cases:
            try:
                result = self.compute_gas_volume(p, n, t)
                if should_succeed:
                    status = "PASS"
                    message = f"Result: {result:.6e} m³"
                else:
                    status = "FAIL"
                    message = "Expected error but calculation succeeded"
            except Exception as e:
                if not should_succeed:
                    status = "PASS"
                    message = f"Correctly caught: {str(e)}"
                else:
                    status = "FAIL"
                    message = f"Unexpected error: {str(e)}"
            
            print(f"{status}: {name:.<30} {message}")
            self.test_results.append((name, status, message))
        
        print("=" * 70)
        passed = sum(1 for _, status, _ in self.test_results if status == "PASS")
        total = len(self.test_results)
        print(f"Test Results: {passed}/{total} passed ({passed/total*100:.1f}%)")
    
    def interactive_mode(self):
        """Run interactive calculation mode"""
        try:
            print("\n" + "=" * 70)
            print("                  INTERACTIVE CALCULATION")
            print("=" * 70)
            
            # Get user inputs with validation
            print("\nPlease enter the following values:")
            gas_pressure = self.get_pressure_input()
            gas_moles = self.get_moles_input()
            gas_temperature = self.get_temperature_input()
            
            # Perform calculation
            gas_volume = self.compute_gas_volume(gas_pressure, gas_temperature, gas_moles)
            
            # Display results
            self.display_results(gas_pressure, gas_moles, gas_temperature, gas_volume)
            
        except KeyboardInterrupt:
            print("\n\nCalculation cancelled by user.")
        except Exception as e:
            print(f"\nAn unexpected error occurred: {e}")
    
    def quick_calculation_mode(self):
        """Quick calculation mode for batch processing"""
        print("\nQuick Calculation Mode (for autograder compatibility)")
        print("Enter three values separated by spaces: pressure moles temperature")
        
        try:
            values = input("Values: ").strip().split()
            if len(values) != 3:
                raise ValueError("Exactly three values required")
            
            gas_pressure = float(values[0])
            gas_moles = float(values[1])
            gas_temperature = float(values[2])
            
            gas_volume = self.compute_gas_volume(gas_pressure, gas_temperature, gas_moles)
            print(f"Gas volume: {gas_volume} m^3")
            
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"Calculation error: {e}")
    
    def main_menu(self):
        """Display main menu and handle user choice"""
        while True:
            print("\n" + "=" * 70)
            print("                           MAIN MENU")
            print("=" * 70)
            print("1. Interactive Calculation")
            print("2. Quick Calculation Mode")
            print("3. Run Test Suite")
            print("4. Exit")
            print("=" * 70)
            
            choice = input("Select an option (1-4): ").strip()
            
            if choice == '1':
                self.interactive_mode()
            elif choice == '2':
                self.quick_calculation_mode()
            elif choice == '3':
                self.run_test_suite()
            elif choice == '4':
                print("\nThank you for using the Gas Volume Calculator!")
                break
            else:
                print("Invalid choice. Please select 1-4.")

def main():
    """Main program entry point"""
    calculator = GasVolumeCalculator()
    calculator.display_welcome()
    calculator.main_menu()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nProgram terminated by user. Goodbye!")
    except Exception as e:
        print(f"\nFatal error: {e}")
        sys.exit(1)