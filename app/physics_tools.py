from pydantic import BaseModel, Field
from typing import Optional
from langchain_core.tools import Tool, StructuredTool


# Define the args schema for the tools
class PhysicsCalculatorInput(BaseModel):
    pass

class KineticEnergyInput(PhysicsCalculatorInput):
    m: float = Field(description="Mass of the object in kilograms (kg)")
    v: float = Field(
        description="Velocity of the object in meters per second (m/s)")

class ForceInput(PhysicsCalculatorInput):
    m: float = Field(description="Mass of the object in kilograms (kg)")
    a: float = Field(
        description="Acceleration of the object "
                    "in meters per second squared (m/s²)"
    )

class PowerInput(PhysicsCalculatorInput):
    W: float = Field(description="Work done in joules (J)")
    t: float = Field(
        description="Time taken in seconds (s) to do the work"
    )

class WorkInput(PhysicsCalculatorInput):
    F: float = Field(description="Force applied in newtons (N)")
    d: float = Field(
        description="Displacement in meters (m) in the direction of the force"
    )

# Define the functions for the tools
def calculate_kinetic_energy(m: float, v: float) -> float:
    """Calculate kinetic energy using the formula Ek = 0.5 * m * v^2.
    Args:
        m (float): Mass of the object in kilograms (kg).
        v (float): Velocity of the object in meters per second (m/s)"""
    return 0.5 * m * v ** 2

def calculate_force(m: float, a: float) -> float:
    """Calculate force using the formula F = m * a.
    Args:
        m (float): Mass of the object in kilograms (kg).
        a (float): Acceleration of the object in meters per second squared (m/s^2)"""
    return m * a

def calculate_power(W: float, t: float) -> float:
    """Calculate power using the formula P = W / t.
    Args:
        W (float): Work done in joules (J).
        t (float): Time taken in seconds (s) to do the work"""
    if t == 0:
        raise ValueError("Time cannot be zero for power calculation.")
    return W / t

def calculate_work(F: float, d: float) -> float:
    """Calculate work using the formula W = F * d.
    Args:
        F (float): Force applied in newtons (N).
        d (float): Displacement in meters (m) in the direction of the force"""
    return F * d

# Creating the tools using the defined functions
tool_calculate_kinetic_energy = StructuredTool.from_function(
    func=calculate_kinetic_energy,
    name="calculate_kinetic_energy",
    description="Calculate kinetic energy using the formula Ek = 0.5 * m * v^2.",
    args_schema=KineticEnergyInput
)

tool_calculate_force = StructuredTool.from_function(
    func=calculate_force,
    name="calculate_force",
    description="Calculate force using the formula F = m * a.",
    args_schema=ForceInput
)

tool_calculate_power = StructuredTool.from_function(
    func=calculate_power,
    name="calculate_power",
    description="Calculate power using the formula P = W / t.",
    args_schema=PowerInput
)

tool_calculate_work = StructuredTool.from_function(
    func=calculate_work,
    name="calculate_work",
    description="Calculate work using the formula W = F * d.",
    args_schema=WorkInput
)

# Checking the tools with example inputs
print(tool_calculate_kinetic_energy.invoke({'m': 2, 'v': 3}))
print(tool_calculate_force.invoke({'m': 5, 'a': 2}))
print(tool_calculate_power.invoke({'W': 100, 't': 5}))
print(tool_calculate_work.invoke({'F': 10, 'd': 5}))