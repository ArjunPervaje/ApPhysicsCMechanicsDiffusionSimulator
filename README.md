# AP Physics C Mechanics: Diffusion Simulator

A Python-based particle diffusion simulator created for AP Physics C Mechanics coursework at Issaquah High School.

## Overview

This simulator models the diffusion of particles in a system, demonstrating key concepts from AP Physics C Mechanics including random motion, kinetic theory, and the behavior of particles at the molecular level. It provides visual and quantitative analysis of how particles spread through space over time.

## Features

- **Particle Diffusion Simulation** — Models realistic particle movement and diffusion patterns
- **Real-time Visualization** — Displays particle motion and distribution
- **Educational Focus** — Demonstrates AP Physics C concepts including:
  - Random molecular motion
  - Brownian motion principles
  - Statistical particle behavior
  - Concentration gradients

## Requirements

- **Python 3.6** or later
- Required libraries (see [Installation](#installation))

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/ArjunPervaje/ApPhysicsCMechanicsDiffusionSimulator.git
   cd ApPhysicsCMechanicsDiffusionSimulator
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
   
   (If `requirements.txt` doesn't exist, common dependencies include):
   ```bash
   pip install matplotlib numpy pygame
   ```

## Usage

Run the simulator:

```bash
python Simulator.py
```

The simulator will launch a visualization showing:
- Particle positions in the system
- Real-time diffusion behavior
- Statistical data on particle distribution

### Customization

You can modify parameters in `Simulator.py` to experiment with different conditions:
- Number of particles
- Simulation speed
- Container size
- Particle interaction rules
- Initial conditions

## Physics Concepts Demonstrated

### Diffusion
The simulation models how particles spread from areas of high concentration to low concentration due to random molecular motion.

### Brownian Motion
Particles exhibit random motion similar to Brownian motion observed in real systems, providing intuition for kinetic molecular theory.

### Statistical Behavior
The simulator demonstrates how individual random particle motion leads to predictable macroscopic diffusion patterns, reinforcing the connection between microscopic and macroscopic physics.

## Project Structure

```
ApPhysicsCMechanicsDiffusionSimulator/
├── Simulator.py      # Main simulation and visualization code
├── LICENSE           # MIT License
└── README.md         # This file
```

## How It Works

1. **Initialization** — Particles are placed in the system with random initial positions
2. **Simulation Loop** — Each time step:
   - Particles move randomly (simulating molecular motion)
   - Positions are updated
   - Visualization is refreshed
3. **Analysis** — The simulator tracks particle distribution over time

## Educational Use

This project is ideal for:
- Understanding particle diffusion at the molecular level
- Visualizing concepts from kinetic molecular theory
- Exploring the relationship between random motion and statistical patterns
- AP Physics C preparation and review

## Customization Ideas

- Add temperature controls to affect particle speed
- Implement walls or barriers to simulate different geometries
- Track concentration changes over time
- Add different particle types with different diffusion rates
- Visualize concentration gradients with color mapping

## Troubleshooting

**Visualization not appearing?**
- Ensure matplotlib or pygame (depending on implementation) is installed
- Try running in a terminal with graphics support

**Slow performance?**
- Reduce the number of particles
- Increase the time step size (though this affects accuracy)
- Lower the visualization refresh rate

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Author

**Arjun Pervaje**

## Acknowledgments

- Created for AP Physics C Mechanics course at Issaquah High School
- Physics concepts from AP Physics C curriculum

---

**Note:** This is an educational simulation and simplifies many real-world complexities of particle diffusion for clarity and computational efficiency.
