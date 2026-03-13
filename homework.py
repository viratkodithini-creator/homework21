import math

def trig_values(angle_degrees):
    """Calculate sin, cos, and tan for a given angle (in degrees)."""
    # Convert degrees to radians
    radians = math.radians(angle_degrees)
    
    # Calculate trigonometric values
    sin_val = math.sin(radians)
    cos_val = math.cos(radians)
    
    # Handle special case for tangent (undefined where cosine = 0)
    if math.isclose(cos_val, 0, abs_tol=1e-10):
        tan_val = float('inf')  # or math.nan
    else:
        tan_val = math.tan(radians)
    
    return sin_val, cos_val, tan_val

# === Main Program ===
if __name__ == "__main__":
    print("🔥 Trigonometric Calculator (Legend Level) 🔥")
    angle = float(input("Enter an angle in degrees: "))
    
    sin_val, cos_val, tan_val = trig_values(angle)
    
    print(f"\nResults for {angle}°:")
    print(f"sin({angle}°) = {sin_val:.6f}")
    print(f"cos({angle}°) = {cos_val:.6f}")
    if tan_val == float('inf'):
        print(f"tan({angle}°) = undefined (infinite)")
    else:
        print(f"tan({angle}°) = {tan_val:.6f}")
