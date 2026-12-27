import matplotlib.pyplot as plt
import matplotlib.patches as patches

def draw_final_flowchart():
    # Increase figure size for better resolution
    fig, ax = plt.subplots(figsize=(10, 14))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 16)
    ax.axis('off')

    # Standard styles compatible with all Matplotlib versions
    # We use 'round' for processes and 'sawtooth' or 'round4' for decisions
    start_style = dict(boxstyle='round,pad=0.8', facecolor='#e3f2fd', edgecolor='#1976d2', lw=2)
    process_style = dict(boxstyle='round,pad=0.5', facecolor='#f5f5f5', edgecolor='#424242', lw=1.5)
    decision_style = dict(boxstyle='round4,pad=0.8', facecolor='#fff9c4', edgecolor='#fbc02d', lw=1.5)

    # --- SENSOR NODE SECTION ---
    # Positions: (x, y, text)
    steps = [
        (5, 14.5, "START: Sensor Node"),
        (5, 13.0, "Collect Medical Data"),
        (5, 11.5, "Generate Shared Session Key"),
        (5, 10.0, "Encrypt Data (LW Crypto)"),
        (5, 8.5, "Generate HMAC"),
        (5, 7.0, "Transmit Data + HMAC")
    ]

    for i, (x, y, text) in enumerate(steps):
        style = start_style if i == 0 else process_style
        ax.text(x, y, text, ha='center', va='center', bbox=style, fontsize=11)
        
        # Draw arrows between steps
        if i < len(steps) - 1:
            ax.annotate('', xy=(x, y - 1.1), xytext=(x, y - 0.4),
                        arrowprops=dict(arrowstyle='->', lw=1.5, color='#333333'))

    # --- TRANSMISSION ---
    ax.annotate('', xy=(5, 5.0), xytext=(5, 6.4),
                arrowprops=dict(arrowstyle='->', lw=2, color='#d32f2f', ls='--'))
    ax.text(5.3, 5.7, "Secure Wireless Channel", color='#d32f2f', fontsize=10, fontweight='bold')

    # --- COORDINATOR NODE SECTION ---
    ax.text(5, 4.5, "Receive Data + HMAC", ha='center', va='center', bbox=process_style)
    ax.annotate('', xy=(5, 3.5), xytext=(5, 4.0), arrowprops=dict(arrowstyle='->', lw=1.5))
    
    ax.text(5, 3.0, "Verify HMAC (Shared Key)", ha='center', va='center', bbox=process_style)
    ax.annotate('', xy=(5, 2.0), xytext=(5, 2.5), arrowprops=dict(arrowstyle='->', lw=1.5))

    # Decision Diamond
    ax.text(5, 1.5, "HMAC Matches?", ha='center', va='center', bbox=decision_style, fontweight='bold')

    # Branches
    # Success Path (Left)
    ax.annotate('Yes', xy=(2.5, 0.5), xytext=(4.2, 1.5), 
                arrowprops=dict(arrowstyle='->', lw=1.5, color='#388e3c'))
    ax.text(2.5, 0.2, "Decrypt Data\n(Success)", ha='center', va='center', 
            bbox=dict(boxstyle='round,pad=0.5', facecolor='#c8e6c9', edgecolor='#388e3c'))

    # Failure Path (Right)
    ax.annotate('No', xy=(7.5, 0.5), xytext=(5.8, 1.5), 
                arrowprops=dict(arrowstyle='->', lw=1.5, color='#d32f2f'))
    ax.text(7.5, 0.2, "Discard Data\n(Failure)", ha='center', va='center', 
            bbox=dict(boxstyle='round,pad=0.5', facecolor='#ffcdd2', edgecolor='#d32f2f'))

    plt.title("IoMT Algorithm Flowchart", fontsize=16, fontweight='bold', pad=20)
    plt.show()

if __name__ == "__main__":
    draw_final_flowchart()