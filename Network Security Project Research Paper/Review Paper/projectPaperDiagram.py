import matplotlib.pyplot as plt
import matplotlib.patches as patches

def draw_final_dfd():
    # 1. Create figure and axis
    fig, ax = plt.subplots(figsize=(12, 8))
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 10)
    ax.axis('off')  # Hide the grid and axes

    # 2. Define consistent styles
    # 'round' for processes, 'circle' for decisions
    box_style = dict(boxstyle='round,pad=0.5', facecolor='#f9f9f9', edgecolor='#333333', linewidth=1.5)
    decision_style = dict(boxstyle='circle,pad=0.3', facecolor='#fff9c4', edgecolor='#fbc02d', linewidth=1.5)
    
    # --- SENSOR NODE (Left Column) ---
    ax.text(3.5, 9.2, 'SENSOR NODE', fontsize=12, fontweight='bold', ha='center', 
            bbox=dict(facecolor='#e1f5fe', edgecolor='#01579b', boxstyle='round,pad=0.3'))
    
    # Steps (x, y) coordinates
    steps_sensor = [
        (3.5, 8.2, "Collect Medical Data"),
        (3.5, 6.8, "Generate Shared Session Key"),
        (3.5, 5.4, "Encrypt Data\n(Lightweight Crypto)"),
        (3.5, 4.0, "Generate HMAC\n(Integrity Check)"),
        (3.5, 2.6, "Transmit Data + HMAC")
    ]
    
    for x, y, text in steps_sensor:
        ax.text(x, y, text, ha='center', va='center', bbox=box_style, fontsize=10)

    # Connect Sensor steps with arrows
    for i in range(len(steps_sensor)-1):
        ax.annotate('', xy=(3.5, steps_sensor[i+1][1] + 0.4), 
                    xytext=(3.5, steps_sensor[i][1] - 0.4),
                    arrowprops=dict(arrowstyle='->', lw=1.2, color='#555555'))

    # --- THE SECURE CHANNEL (Center) ---
    ax.annotate('', xy=(9.5, 2.6), xytext=(5.3, 2.6), 
                arrowprops=dict(arrowstyle='-|>', lw=2, color='red'))
    ax.text(7.4, 3.0, "Encrypted Payload\n+ HMAC", ha='center', fontsize=9, fontweight='bold', color='red')

    # --- COORDINATOR NODE (Right Column) ---
    ax.text(12.5, 9.2, 'COORDINATOR NODE', fontsize=12, fontweight='bold', ha='center', 
            bbox=dict(facecolor='#e8f5e9', edgecolor='#1b5e20', boxstyle='round,pad=0.3'))

    # Coordinator Steps
    ax.text(12.5, 2.6, "Receive Data + HMAC", ha='center', va='center', bbox=box_style)
    ax.text(12.5, 4.0, "Verify HMAC\n(Shared Key)", ha='center', va='center', bbox=box_style)
    
    # Decision Point
    ax.text(12.5, 5.6, "HMAC\nMatch?", ha='center', va='center', bbox=decision_style, fontsize=9, fontweight='bold')

    # Outcome Nodes
    ax.text(10.5, 7.5, "Decrypt Data\n(Success)", ha='center', va='center', 
            bbox=dict(boxstyle='round,pad=0.5', facecolor='#c8e6c9', edgecolor='#2e7d32'))
    ax.text(14.5, 7.5, "Discard Data\n(Failure)", ha='center', va='center', 
            bbox=dict(boxstyle='round,pad=0.5', facecolor='#ffcdd2', edgecolor='#c62828'))

    # Connect Coordinator steps
    ax.annotate('', xy=(12.5, 3.6), xytext=(12.5, 3.0), arrowprops=dict(arrowstyle='->', lw=1.2))
    ax.annotate('', xy=(12.5, 5.2), xytext=(12.5, 4.4), arrowprops=dict(arrowstyle='->', lw=1.2))
    
    # Connect Decision to Outcomes
    ax.annotate('Yes', xy=(10.5, 7.1), xytext=(12.0, 5.8), arrowprops=dict(arrowstyle='->', lw=1.2, color='green'))
    ax.annotate('No', xy=(14.5, 7.1), xytext=(13.0, 5.8), arrowprops=dict(arrowstyle='->', lw=1.2, color='red'))

    plt.title("A Lightweight Secure Framework for Sensor-to-Coordinator Data Transmission in IoMT", fontsize=15, fontweight='bold', pad=20)
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    draw_final_dfd()