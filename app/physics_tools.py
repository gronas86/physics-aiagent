from pydantic import BaseModel, Field
from typing import Optional
from langchain_core.tools import Tool, StructuredTool


# Define the args schema for the tools
class PhysicsCalculatorInput(BaseModel):
    pass

class KineticEnergyInput(PhysicsCalculatorInput):
    mass: float = Field(description="Mass of the object in kilograms (kg)")
    velocity: float = Field(
        description="Velocity of the object in meters per second (m/s)")

class ForceInput(PhysicsCalculatorInput):
    mass: float = Field(description="Mass of the object in kilograms (kg)")
    acceleration: float = Field(
        description="Acceleration of the object "
                    "in meters per second squared (m/s²)"
    )

class PowerInput(PhysicsCalculatorInput):
    work: float = Field(description="Work done in joules (J)")
    time: float = Field(
        description="Time taken in seconds (s) to do the work"
    )

class WorkInput(PhysicsCalculatorInput):
    force: float = Field(description="Force applied in newtons (N)")
    displacement: float = Field(
        description="Displacement in meters (m) in the direction of the force"
    )

# Define the functions for the tools
def calculate_kinetic_energy(mass: float, velocity: float) -> float:
    """Calculate kinetic energy using the formula Ek = 0.5 * m * v^2.
    Args:
        mass of the object in kilograms (kg).
        velocity of the object in meters per second (m/s)"""
    return 0.5 * mass * velocity ** 2

def calculate_force(mass: float, acceleration: float) -> float:
    """Calculate force using the formula F = m * a.
    Args:
        mass of the object in kilograms (kg).
        acceleration of the object in meters per second squared (m/s^2)"""
    return mass * acceleration

def calculate_power(work: float, time: float) -> float:
    """Calculate power using the formula P = W / t.
    Args:
        work done in joules (J).
        time taken in seconds (s) to do the work"""
    if time == 0:
        raise ValueError("Time cannot be zero for power calculation.")
    return work / time

def calculate_work(force: float, displacement: float) -> float:
    """Calculate work using the formula W = F * d.
    Args:
        force applied in newtons (N).
        displacement in meters (m) in the direction of the force"""
    return force * displacement

# Creating the tools using the defined functions
tool_calculate_kinetic_energy = StructuredTool.from_function(
    func=calculate_kinetic_energy,
    name="calculate_kinetic_energy",
    description=("Calculate kinetic energy 'Ek' "
                 "using the mass 'm' and velocity 'v' "
                 "formula Ek = 0.5 * m * v^2."),
    args_schema=KineticEnergyInput
)

tool_calculate_force = StructuredTool.from_function(
    func=calculate_force,
    name="calculate_force",
    description=("Calculate force 'F' "
                 "using the mass 'm' and acceleration 'a'  "
                 "formula F = m * a."),
    args_schema=ForceInput
)

tool_calculate_power = StructuredTool.from_function(
    func=calculate_power,
    name="calculate_power",
    description=("Calculate power 'P' "
                 "using the work 'W' and time 't' in seconds "
                 "formula P = W / t."),
    args_schema=PowerInput
)

tool_calculate_work = StructuredTool.from_function(
    func=calculate_work,
    name="calculate_work",
    description=("Calculate work 'W' "
                 "using the force 'F' and displacement 'd' in meters (m)"
                 "formula W = F * d."),
    args_schema=WorkInput
)
if __name__ == '__main__':
    # Checking the tools with example inputs
    print(tool_calculate_kinetic_energy.invoke({'mass': 2, 'velocity': 3}))
    print(tool_calculate_force.invoke({'mass': 5, 'acceleration': 2}))
    print(tool_calculate_power.invoke({'work': 100, 'time': 5}))
    print(tool_calculate_work.invoke({'force': 10, 'displacement': 5}))