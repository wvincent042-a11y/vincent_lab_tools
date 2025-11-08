# LabTools 🧪

A collection of scientific computing tools and utilities for laboratory research, data analysis, and unit conversions.

> **Status**: 🚧 Under Active Development

## Overview

LabTools is an open-source Python library designed to provide researchers, scientists, and students with reliable, well-tested computational tools for laboratory applications. Our mission is to create robust, user-friendly software that handles edge cases gracefully and produces accurate, physically meaningful results.

## Features

### 🔬 Current Tools

#### **Gas Volume Calculator** (`gas_volume_calculator.py`)
- **Ideal Gas Law Solver**: Calculate gas volumes using PV = nRT with comprehensive error handling
- **Multiple Operation Modes**: Interactive, quick calculation, and test suite modes
- **Comprehensive Error Handling**: Validates physical constraints and mathematical boundaries
- **Multiple Unit Support**: m³, liters, mL, ft³ conversions
- **Robust Input Validation**: Handles edge cases, invalid inputs, and extreme values
- **Built-in Test Suite**: Automated testing for all edge cases

#### **Unit Converter** (`unit_converter.py`)
- **Multiple Conversion Types**: Force, length, pressure, power, flow rate, and temperature
- **Precise Conversion Factors**: Industry-standard conversion constants
- **Extensible Architecture**: Easy to add new conversion types
- **Batch Processing**: Convert multiple units simultaneously

### 🛠️ Technical Excellence

- **Comprehensive Testing**: Extensive test suites for all tools
- **Production-Ready Code**: Professional error handling and validation
- **User-Friendly Interfaces**: Both interactive and programmatic access
- **Physical Constraint Validation**: Ensures scientifically meaningful results
- **Modular Design**: Easy to extend and maintain

## Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/labtools.git
cd labtools

# No external dependencies required - uses only Python standard library
```

## Quick Start

### Gas Volume Calculator

```python
from gas_volume_calculator import GasVolumeCalculator

# Simple usage
calculator = GasVolumeCalculator()
volume = calculator.compute_gas_volume(
    pressure=100000,    # Pascals
    moles=1.0,          # mol
    temperature=273.15  # Kelvin
)
print(f"Volume: {volume} m³")
```

Run interactively:
```bash
python gas_volume_calculator.py
```

### Unit Converter

```python
from unit_converter import conversions

# Convert pounds force to newtons
result = conversions[0]['formula'](10)  # 10 pounds to newtons
print(f"10 pounds force = {result:.2f} newtons")
```

Run the converter:
```bash
python unit_converter.py
```

## Usage Examples

### Gas Volume Calculations

**Interactive Mode:**
```
======================================================
                  GAS VOLUME CALCULATOR
======================================================
Please enter the following values:
Enter pressure in Pascals (> 0): 101325
Enter number of moles (≥ 0): 1.0
Enter temperature in Kelvin (≥ 0): 273.15

======================================================
                      CALCULATION RESULTS
======================================================
Pressure (P):           101,325.00 Pa
Moles (n):                 1.000000 mol
Temperature (T):          273.15 K
Gas constant (R):     8.3144621 J/(mol·K)
------------------------------------------------------
Gas volume (V):          0.022413968 m³
                       22.413968 liters
                    22413.97 mL
                        0.791536 ft³
======================================================
```

### Unit Conversions

```
Please enter the quantity to be converted: 10
10.00 pounds force is equivalent to 44.48 newtons
10.00 meters is equivalent to 32.81 feet
10.00 atmospheres is equivalent to 1013.25 kilopascals
10.00 watts is equivalent to 34.12 BTU per hour
10.00 liters per second is equivalent to 158.50 US gallons per minute
10.00 degrees Celsius is equivalent to 50.00 degrees Fahrenheit
```

## Tools Roadmap

### 🔄 In Development
- [ ] **Solution Dilution Calculator**
- [ ] **pH and Buffer Calculator**
- [ ] **Chemical Equation Balancer**

### 📋 Planned Features
- [ ] **Spectroscopy Tools**
  - Wavelength converters
  - Energy calculations
  - Spectral analysis utilities

- [ ] **Kinetics Calculator**
  - Reaction rate calculations
  - Half-life computations
  - Arrhenius equation solver

- [ ] **Thermodynamics**
  - Enthalpy/entropy calculations
  - Gibbs free energy
  - Equilibrium constants

- [ ] **Statistics & Data Analysis**
  - Error propagation
  - Statistical tests for experimental data
  - Curve fitting utilities

## API Documentation

### GasVolumeCalculator Class

```python
calculator = GasVolumeCalculator()

# Main calculation method
volume = calculator.compute_gas_volume(pressure, temperature, moles)

# Interactive modes
calculator.interactive_mode()      # User-friendly prompts
calculator.quick_calculation_mode() # Batch processing
calculator.run_test_suite()        # Run automated tests
```

### Unit Converter

The converter provides predefined conversions:
- Pounds force → Newtons
- Meters → Feet  
- Atmospheres → Kilopascals
- Watts → BTU per hour
- Liters/second → US gallons/minute
- Celsius → Fahrenheit

## Error Handling

Both tools include comprehensive error handling:

- **Invalid inputs**: Non-numeric values, empty inputs
- **Physical impossibilities**: Negative pressure, negative Kelvin
- **Mathematical errors**: Division by zero, overflow conditions
- **Edge cases**: Zero moles, absolute zero temperature

## Contributing

We welcome contributions from scientists, developers, and researchers!

### 🐛 Report Bugs
Found an issue? Please create a bug report with:
- Detailed description
- Steps to reproduce
- Expected vs actual behavior

### 💡 Suggest New Tools
Have an idea for a useful lab tool? Open a feature request with:
- Tool description and purpose
- Use cases and examples
- Proposed interface design

### 🔧 Development Guidelines
- Write comprehensive tests for new features
- Include error handling for edge cases
- Follow existing code style and structure
- Update documentation when adding features

## Testing

```bash
# Run gas calculator tests
python gas_volume_calculator.py
# Then select option 3 "Run Test Suite"

# Test unit conversions
python unit_converter.py
# Enter various test values to verify conversions
```

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Support

- 📚 Documentation: In-code docstrings and examples
- 🐛 Issue Tracker: GitHub Issues
- 💬 Discussions: GitHub Discussions

## Acknowledgments

- Inspired by the needs of research laboratories worldwide
- Built with best practices from scientific Python community
- Thanks to all contributors and testers

---

<div align="center">

**LabTools** - *Making computational science more accessible, one tool at a time* 🔬

</div>
