import math

def calculate_motor_requirements():
    print("=== Motor Requirement Calculator for 4-Wheeled Differential Drive Robot ===\n")

    # User inputs
    m = float(input("Enter total robot mass (kg): "))
    r = float(input("Enter wheel radius (m): "))
    track = float(input("Enter track width (m): "))
    a = float(input("Enter desired acceleration (m/s^2): "))
    Crr = float(input("Enter rolling resistance coefficient (e.g., 0.015): "))
    grade = float(input("Enter maximum incline grade (as decimal, e.g., 0.1 for 10%): "))
    mu_lat = float(input("Enter lateral friction coefficient (e.g., 0.7): "))
    v = float(input("Enter top speed (m/s): "))
    gear_ratio = float(input("Enter gearbox ratio (e.g., 9 for 9:1): "))
    efficiency = float(input("Enter drivetrain efficiency (0–1, e.g., 0.9): "))

    # New inputs for electrical calculations
    V_supply = float(input("Enter motor supply voltage (V): "))
    Kt = float(input("Enter motor torque constant (Nm/A): "))
    safety_factor = float(input("Enter safety margin multiplier (e.g., 1.5): "))

    g = 9.81

    # Forces and torques
    F_accel_total = m * a
    F_rr_total = m * g * Crr
    F_grade_total = m * g * grade

    F_total_long_total = F_accel_total + F_rr_total + F_grade_total
    F_total_long_per_wheel = F_total_long_total / 4
    T_total_long_per_wheel = F_total_long_per_wheel * r
    P_per_wheel = F_total_long_per_wheel * v

    # Skid steering resistance
    M_resist_total = m * g * mu_lat * (track / 2)
    T_skid_per_wheel = M_resist_total / 4  # 2 wheels per side

    # Motor torque
    motor_T_required_long = T_total_long_per_wheel / (gear_ratio * efficiency)
    motor_T_required_skid = T_skid_per_wheel / (gear_ratio * efficiency)

    # Motor power (mechanical)
    motor_P_required_long = P_per_wheel / (gear_ratio * efficiency)
    motor_P_required_long_kW = motor_P_required_long / 1000

    # Motor speed (RPM)
    wheel_RPM = (v / (2 * math.pi * r)) * 60
    motor_RPM = wheel_RPM * gear_ratio

    # Electrical current draw (based on torque constant)
    I_continuous = motor_T_required_long / Kt
    I_peak = (motor_T_required_skid * safety_factor) / Kt

    # Power check (approx. electrical)
    P_electrical_cont = V_supply * I_continuous / 1000
    P_electrical_peak = V_supply * I_peak / 1000

    # Output
    print("\n=== RESULTS ===")
    print(f"Total longitudinal force (accel+rr+grade): {F_total_long_total:.2f} N")
    print(f"Per-wheel force: {F_total_long_per_wheel:.2f} N")
    print(f"Per-wheel torque (at wheel): {T_total_long_per_wheel:.2f} N·m")
    print(f"Per-wheel power at {v} m/s: {P_per_wheel:.2f} W")
    print(f"Resistive yaw moment (in-place spin): {M_resist_total:.2f} N·m total")
    print(f"Per-wheel torque to overcome skid resistance: {T_skid_per_wheel:.2f} N·m")

    print("\n--- After Gearbox ---")
    print(f"Motor torque (for driving): {motor_T_required_long:.2f} N·m")
    print(f"Motor torque (for skid turning): {motor_T_required_skid:.2f} N·m")
    print(f"Motor mechanical power per wheel: {motor_P_required_long_kW:.3f} kW")
    print(f"Motor speed at top speed: {motor_RPM:.1f} RPM")

    print("\n--- Electrical Estimates ---")
    print(f"Continuous current draw: {I_continuous:.2f} A")
    print(f"Peak current draw (skid x safety): {I_peak:.2f} A")
    print(f"Continuous electrical power: {P_electrical_cont:.2f} kW")
    print(f"Peak electrical power: {P_electrical_peak:.2f} kW")

    print("\nRecommended motor rating:")
    print(f"  • Continuous torque ≥ {motor_T_required_long * safety_factor:.2f} N·m")
    print(f"  • Peak torque ≥ {motor_T_required_skid * safety_factor:.2f} N·m")
    print(f"  • Power ≥ {motor_P_required_long_kW * safety_factor:.2f} kW")
    print(f"\nNote: Always size motor controller and battery to handle peak current safely.\n")

if __name__ == "__main__":
    calculate_motor_requirements()
